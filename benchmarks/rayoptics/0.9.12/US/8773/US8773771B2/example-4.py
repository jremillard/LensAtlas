"""US8773771B2/example-4: miniature camera lens, 4 elements, 3 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3 / 2.3
HALF_FIELD = 37.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.04, None),  # 1: stop
    (2.229, 0.76, (1.53368, 55.9)),
    (-1.462, 0.05, None),
    (-3.353, 0.4, (1.58366, 30.31)),
    (2.059, 0.44, None),  # 5
    (-3.764, 0.72, (1.53368, 55.9)),
    (-0.621, 0.11, None),
    (-7.309, 0.4, (1.53368, 55.9)),
    (0.798, 0.68, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.518, -8.11644e-02, -4.15925e-02, -2.31418e-01, 9.92807e-02, -3.66576e-02, 0.0, 0.0),
    3: (-10.897, -3.59669e-01, 3.53623e-01, -2.22157e-01, -2.26589e-02, 2.56664e-02, 0.0, 0.0),
    4: (-61.18, -2.58421e-01, 1.56164e-01, 2.41692e-01, -6.76689e-02, -6.45754e-02, 0.0, 0.0),
    5: (-12.189, 5.49e-02, -7.45769e-02, 4.07218e-02, 3.26149e-02, -8.90966e-03, 0.0, 0.0),
    6: (-3.054, -1.34017e-01, 3.47204e-01, -2.78789e-01, 7.26807e-02, 4.9126e-03, 3.80187e-03, -6.24376e-03),
    7: (-3.223, -2.91587e-01, 3.36957e-01, -1.06202e-01, 1.37025e-02, 9.11053e-04, 2.29848e-04, 3.14798e-04),
    9: (-7.012, -8.12111e-02, 2.18012e-02, -4.95386e-03, 4.17679e-04, -4.33456e-06, -8.24676e-07, -1.42705e-06),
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
