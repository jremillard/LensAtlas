"""US10598901B2/embodiment-2: miniature camera lens, 6 elements, 4.03 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.03 / 2.2
HALF_FIELD = 43.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.098, 0.411, (1.5449, 55.93)),
    (10.863, 0.04, None),
    (4.645, 0.24, (1.8467, 23.78)),
    (3.432, 0.393, None),  # 5
    (-3.901, 0.23, (1.6713, 19.24)),
    (-12.976, 0.058, None),
    (7.644, 0.493, (1.7292, 54.68)),
    (-11.585, 0.776, None),
    (13.166, 0.599, (1.5352, 56.09)),  # 10
    (-2.221, 0.816, None),
    (-1.62, 0.31, (1.5352, 56.09)),
    (6.774, 0.129, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14827, 1.4382e-02, 7.799e-03, -1.2713e-02, 1.8779e-02, -4.6716e-03, -2.7182e-03, 3.9225e-03),
    3: (-48.912, 9.4481e-03, -9.2437e-04, 2.0395e-02, 7.1034e-04, -1.2381e-02, 9.8564e-03, 8.088e-03),
    4: (-16.785, -2.8813e-02, -4.449e-03, 1.4344e-02, 1.0036e-02, -8.9955e-04, -2.1572e-03, 1.704e-03),
    5: (0.58281, -6.2548e-02, -1.0347e-02, -4.8012e-04, 3.5313e-03, 2.3439e-03, 5.9397e-03, -9.971e-03),
    6: (9.6717, -1.4807e-02, -2.0872e-02, -2.2488e-02, 4.2565e-03, -1.0194e-02, -1.3117e-02, 1.7262e-02),
    7: (61.067, -3.6787e-02, 4.3872e-02, 1.513e-02, -2.0807e-02, 1.39e-03, -2.5545e-03, 2.8939e-03),
    8: (2.9186, -9.5412e-02, 5.2508e-02, -2.1605e-03, -2.5396e-03, -1.0382e-04, -2.3448e-04, 3.088e-04),
    9: (-9.4849, -6.876e-02, -2.0282e-03, -7.6822e-04, 3.4055e-03, -3.2699e-04, 1.5853e-04, 1.8734e-04),
    10: (44.475, -2.5175e-02, 3.559e-03, -3.7675e-03, 2.4054e-04, -2.8279e-05, -7.8886e-07, 2.6256e-06),
    11: (-0.36657, 3.1758e-02, 4.8289e-03, -1.8872e-03, 2.6978e-04, -3.1023e-06, -3.6846e-07, -2.1482e-07),
    12: (-3.0133, -3.987e-02, 8.2725e-03, 1.3649e-04, -6.6315e-05, -7.313e-06, 1.3242e-06, -4.5074e-08),
    13: (3.6248, -3.0727e-02, 3.37e-03, -2.7243e-04, 4.7025e-06, -4.3534e-06, 8.0863e-07, -4.2536e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
