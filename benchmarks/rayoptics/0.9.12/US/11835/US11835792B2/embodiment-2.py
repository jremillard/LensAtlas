"""US11835792B2/embodiment-2: miniature camera lens, 5 elements, 3.766 mm, f/2.25. RayOptics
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
EPD = 3.766 / 2.25
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.258, None),  # 1: stop
    (1.293, 0.586, (1.5444, 55.82)),
    (-28.798, 0.05, None),
    (-7.409, 0.209, (1.67, 19.39)),
    (7.127, 0.35, None),  # 5
    (-3.621, 0.341, (1.6501, 21.44)),
    (-4.395, 0.422, None),
    (-27.69, 0.4, (1.64, 23.54)),
    (8.038, 0.234, None),
    (1.619, 0.774, (1.5444, 55.82)),  # 10
    (1.46, 0.25, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.603, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40752, -3.0189e-03, 1.3805e-01, -9.5631e-01, 3.6711e+00, -9.5902e+00, 1.586e+01, -1.6522e+01, 9.7e+00, -2.3983e+00),
    3: (99.0, 6.9145e-02, -2.9319e-01, 5.9459e-01, -1.6309e+00, 3.4279e+00, -4.4455e+00, 3.616e+00, -1.9035e+00, 5.1449e-01),
    4: (-98.403, 2.7082e-01, -6.4696e-01, 2.9517e+00, -1.2146e+01, 3.8775e+01, -8.2171e+01, 1.1143e+02, -8.7083e+01, 2.9767e+01),
    5: (31.751, 2.433e-01, -1.1288e-01, -1.9625e+00, 2.1163e+01, -1.0318e+02, 2.9558e+02, -4.9528e+02, 4.4818e+02, -1.6579e+02),
    6: (1.458, -1.0729e-01, -1.8726e-01, -7.9121e-01, 6.764e+00, -2.3709e+01, 4.2519e+01, -3.7419e+01, 1.2295e+01, 6.7705e-01),
    7: (-18.058, -8.6882e-02, -1.8898e-01, 2.4306e-01, -1.5388e-01, 1.1776e-01, -3.1614e-02, -2.9446e-01, 6.9432e-01, -3.8482e-01),
    8: (-99.0, 1.1751e-02, -1.3971e-01, 3.2021e-01, -1.0414e+00, 1.8043e+00, -1.8054e+00, 1.0376e+00, -3.1173e-01, 3.7491e-02),
    9: (-93.412, -2.4492e-01, 5.2399e-01, -8.1085e-01, 7.9446e-01, -5.2157e-01, 2.2765e-01, -6.2654e-02, 9.7788e-03, -6.5873e-04),
    10: (-10.249, -2.2955e-01, 1.2267e-01, -4.1257e-02, 1.089e-02, -2.2354e-03, 3.2419e-04, -2.9899e-05, 1.5363e-06, -3.3066e-08),
    11: (-2.5973, -1.9545e-01, 1.1676e-01, -5.4679e-02, 1.7721e-02, -3.798e-03, 5.1677e-04, -4.2278e-05, 1.878e-06, -3.4564e-08),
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
