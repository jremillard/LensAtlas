"""US11209623B2/embodiment-2: miniature camera lens, 6 elements, 3.742 mm, f/2.03. RayOptics
0.9.12.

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
EPD = 3.742 / 2.03
HALF_FIELD = 40.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (2.323, 0.249, (1.6713, 19.24)),
    (2.71, 0.033, None),
    (3.392, 0.63, (1.5449, 55.93)),
    (-3.799, 0.02, None),  # 5
    (3.85, 0.323, (1.6713, 19.24)),
    (2.037, 0.542, None),
    (-3.224, 0.258, (1.651, 21.51)),
    (-18.283, 0.118, None),
    (-19.325, 0.592, (1.5449, 55.93)),  # 10
    (-1.191, 0.648, None),
    (-14.44, 0.353, (1.5449, 55.93)),
    (1.648, 0.74, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1156, -6.2757e-02, -1.5226e-01, 2.1224e-01, -7.7066e-02, -5.7518e-01, 9.2487e-01, -4.1382e-01),
    3: (-0.92203, -9.6897e-02, -5.456e-02, 3.0843e-03, -1.515e-02, 1.7656e-02, 3.2559e-02, -3.03e-02),
    4: (4.9267, 2.678e-03, 6.0872e-02, -6.0299e-02, 3.8671e-02, 1.1821e-02, -3.2941e-02, 1.046e-02),
    5: (1.4996, 8.7201e-03, -7.1515e-03, 3.7063e-02, -3.7645e-05, -1.0259e-02, -1.7963e-02, 1.1751e-02),
    6: (0.0, -7.4168e-02, -4.4162e-02, 1.1717e-02, 1.7157e-02, -2.4471e-03, -2.7303e-02, 1.9278e-02),
    7: (-4.0864, 8.4017e-03, -4.479e-02, 2.3264e-02, 1.3942e-02, -8.8564e-03, -1.0405e-02, 7.653e-03),
    8: (-0.050332, -1.3038e-01, 5.4084e-02, -2.9105e-03, -1.0446e-02, 9.1847e-03, 2.0431e-02, -1.4791e-02),
    9: (0.0, -1.9346e-01, 1.133e-02, 1.158e-02, 1.5337e-03, 1.2832e-03, 1.1985e-03, 8.445e-04),
    10: (106.56, -8.2744e-02, -4.9014e-02, 2.4823e-02, 4.5379e-03, -3.559e-03, -1.6926e-03, 7.3438e-04),
    11: (-2.9288, -4.5886e-02, 2.0613e-02, -2.8253e-03, -2.2571e-03, 5.4476e-04, 3.7324e-04, -1.0181e-04),
    12: (0.0, -3.7346e-02, 8.3096e-03, -6.5383e-04, 3.1228e-05, -1.3495e-06, -1.1826e-07, 1.4884e-08),
    13: (-7.8586, -3.1467e-02, 5.2121e-03, -7.0966e-04, 4.0018e-05, -1.4344e-07, -1.0027e-07, 6.6651e-09),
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
