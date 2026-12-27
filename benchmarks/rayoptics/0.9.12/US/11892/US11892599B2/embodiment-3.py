"""US11892599B2/embodiment-3: miniature camera lens, 9 elements, 8.422 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 8.422 / 1.9
HALF_FIELD = 36.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.806, None),  # 1: stop
    (3.538, 1.181, (1.5444, 55.82)),
    (35.233, 0.158, None),
    (6.585, 0.564, (1.64, 23.54)),
    (3.495, 0.59, None),  # 5
    (15.097, 0.909, (1.5444, 55.82)),
    (-24.802, 0.113, None),
    (-21.688, 0.429, (1.5444, 55.82)),
    (-24.113, 0.374, None),
    (-22.09, 0.558, (1.5444, 55.82)),  # 10
    (-23.946, 0.248, None),
    (-4.493, 0.49, (1.64, 23.54)),
    (-5.619, 0.115, None),
    (6.39, 0.65, (1.5444, 55.82)),
    (-24.998, 0.158, None),  # 15
    (-14.199, 0.65, (1.5444, 55.82)),
    (-87.757, 0.71, None),
    (28.104, 0.903, (1.5346, 55.69)),
    (3.535, 0.987, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14113, 4.2916e-04, -4.8377e-04, 2.5848e-04, -6.9123e-05, 1.0617e-05, -5.7632e-07, -4.327e-09),
    3: (45.263, -1.3261e-02, 8.1264e-03, -2.3984e-03, 4.0907e-04, -3.5736e-05, 1.2141e-06, -3.0199e-08),
    4: (-31.854, -1.5414e-02, 9.037e-03, -2.5105e-03, 4.0049e-04, -3.5768e-05, 1.3426e-06, -5.0892e-08),
    5: (-12.766, 1.463e-02, -4.8264e-03, 2.3516e-03, -5.8524e-04, 7.5037e-05, -3.5937e-06, 1.293e-08),
    6: (-65.419, -2.2433e-03, -1.5302e-04, 1.6793e-04, -4.1039e-05, 5.7421e-06, -2.7001e-07, -8.0806e-09),
    7: (100.8, -8.1687e-04, -4.8551e-04, -1.3239e-05, -8.8569e-06, 9.658e-08, 2.4449e-08, 3.9808e-09),
    8: (60.022, -3.0425e-03, -1.4617e-04, -8.6506e-05, -4.5851e-06, -3.7971e-08, 1.3729e-09, -4.433e-09),
    9: (89.118, -5.8285e-03, -8.2305e-04, 2.3066e-05, -4.5353e-06, -2.097e-07, -9.3785e-08, -1.1064e-08),
    10: (60.489, -8.2963e-03, -1.2279e-03, -1.1652e-04, 8.69e-06, 8.0889e-07, 7.285e-08, -8.9966e-09),
    11: (73.778, -1.7144e-02, 2.5623e-03, -5.3999e-04, -1.2635e-04, 7.2781e-05, -1.0541e-05, 5.1404e-07),
    12: (1.1803, -5.7185e-03, 5.3532e-03, -2.0716e-03, 4.3093e-04, -4.0434e-05, 1.2626e-06, -6.7284e-10),
    13: (-10.092, -1.835e-02, 5.7287e-03, -1.4873e-03, 2.3438e-04, -1.8816e-05, 6.0409e-07, -6.7936e-10),
    14: (-24.56, -3.8668e-03, 9.2561e-04, -4.3237e-04, 5.6772e-05, -4.0321e-06, 1.3516e-07, -7.4351e-10),
    15: (-286.98, 1.2684e-03, 3.283e-04, -1.2942e-04, 1.1775e-05, -4.1497e-07, 4.2183e-09, 7.313e-12),
    16: (-33.585, 1.5997e-03, 2.9785e-04, -1.3023e-04, 1.1939e-05, -4.0727e-07, 4.2566e-09, -1.3566e-12),
    17: (47.108, 5.3182e-05, 2.8498e-04, -1.3029e-04, 1.1933e-05, -4.0774e-07, 4.4272e-09, 8.8328e-12),
    18: (20.56, -3.476e-02, 4.2338e-03, -2.8802e-04, 1.4488e-05, -5.3334e-07, 1.1891e-08, -1.1424e-10),
    19: (-3.2153, -2.5691e-02, 3.6429e-03, -3.6867e-04, 2.4417e-05, -9.8069e-07, 2.1321e-08, -1.9019e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
