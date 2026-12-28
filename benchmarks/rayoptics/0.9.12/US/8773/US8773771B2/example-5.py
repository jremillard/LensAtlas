"""US8773771B2/example-5: miniature camera lens, 4 elements, 3 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3 / 2.2
HALF_FIELD = 37.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (2.227, 0.79, (1.53368, 55.9)),
    (-1.464, 0.05, None),
    (-3.35, 0.39, (1.58366, 30.31)),
    (2.053, 0.44, None),  # 5
    (-3.779, 0.72, (1.53368, 55.9)),
    (-0.622, 0.11, None),
    (-7.507, 0.4, (1.53368, 55.9)),
    (0.799, 0.68, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.55, -8.06882e-02, -4.02224e-02, -2.30828e-01, 9.62003e-02, -4.85076e-02, 0.0, 0.0),
    3: (-10.955, -3.60275e-01, 3.52684e-01, -2.21528e-01, -1.82257e-02, 3.73561e-02, 0.0, 0.0),
    4: (-59.899, -2.57936e-01, 1.58385e-01, 2.43965e-01, -6.49317e-02, -6.77801e-02, 0.0, 0.0),
    5: (-12.113, 5.50624e-02, -7.39045e-02, 4.29937e-02, 3.64779e-02, -7.44165e-03, 0.0, 0.0),
    6: (-3.322, -1.334e-01, 3.47297e-01, -2.79014e-01, 7.23383e-02, 4.71426e-03, 3.67525e-03, -5.69845e-03),
    7: (-3.229, -2.91677e-01, 3.37029e-01, -1.06206e-01, 1.36341e-02, 8.08565e-04, 1.30084e-04, 2.18372e-04),
    9: (-7.06, -8.10147e-02, 2.17944e-02, -4.95708e-03, 4.16311e-04, -4.94297e-06, -9.4088e-07, -1.31054e-06),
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
