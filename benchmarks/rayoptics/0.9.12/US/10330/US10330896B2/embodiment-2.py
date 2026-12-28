"""US10330896B2/embodiment-2: miniature camera lens, 7 elements, 4.143 mm, f/1.78. RayOptics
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
EPD = 4.143 / 1.78
HALF_FIELD = 39.635

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.232, None),  # 1: stop
    (2.175, 0.651, (1.5462, 55.95)),
    (20.882, 0.04, None),
    (5.052, 0.259, (1.658, 21.49)),
    (3.195, 0.532, None),  # 5
    (-5.526, 0.37, (1.658, 21.49)),
    (-7.081, 0.053, None),
    (16.777, 0.547, (1.5462, 55.95)),
    (16.618, 0.318, None),
    (38.444, 0.726, (1.5462, 55.95)),  # 10
    (-1.339, 0.071, None),
    (-18.56, 0.499, (1.8498, 21.5)),
    (-123.128, 0.351, None),
    (-5.038, 0.252, (1.7272, 44.96)),
    (2.291, 0.5, None),  # 15
    (0.0, 0.21, (1.5187, 64.17)),
    (0.0, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21132, 1.0084e-02, -2.4606e-03, 2.2641e-04, 8.9506e-04, -1.2551e-05, -6.9273e-04, -7.3231e-05),
    3: (-99.0, -2.4047e-02, 4.6405e-03, -5.8359e-04, 6.7982e-04, -2.7332e-04, -9.7413e-04, -1.7967e-04),
    4: (-31.913, -3.6663e-02, -6.7834e-03, 1.0294e-02, -1.6969e-03, 1.4451e-03, 7.3953e-04, -1.8146e-03),
    5: (-10.455, -1.5905e-02, -1.4859e-02, -5.1867e-04, -4.2187e-03, 9.4987e-04, 2.9379e-03, -3.2969e-03),
    6: (16.933, -4.5383e-02, -3.2029e-02, -3.645e-02, 4.9818e-03, 8.5719e-03, -9.0242e-03, 6.4276e-03),
    7: (27.836, -1.3708e-02, -3.7733e-02, 8.7797e-03, 7.0505e-03, -1.6893e-03, -1.6308e-03, 1.5618e-03),
    8: (85.187, -5.041e-02, 1.3825e-02, 1.3968e-03, -4.5118e-05, -2.347e-04, -2.155e-04, 1.2947e-04),
    9: (-99.007, -7.3895e-02, 1.5392e-03, 2.6976e-03, -1.7479e-04, -3.4985e-04, -3.788e-05, 1.0999e-04),
    10: (-39.797, -4.154e-02, 9.0496e-04, -1.0216e-04, -1.198e-03, 1.277e-04, 8.9696e-05, -6.0728e-06),
    11: (-3.4378, -3.5412e-02, 1.7915e-02, -1.0401e-03, -4.4103e-04, -2.9451e-05, 1.0657e-05, -4.7659e-07),
    12: (12.785, -1.475e-02, -2.7537e-04, 3.5224e-04, 7.1196e-06, -3.2592e-05, 2.8202e-07, 9.5215e-07),
    13: (-97.01, -8.7027e-03, 1.2881e-04, 7.0469e-05, 6.9618e-06, -8.1808e-07, -1.095e-07, 2.5627e-08),
    14: (1.1654, -3.6683e-03, 2.3367e-03, 4.3727e-05, -1.3715e-05, -1.1251e-06, -1.9661e-08, 1.1416e-08),
    15: (-13.785, -2.4617e-02, 4.3286e-03, -5.1463e-04, 1.9923e-05, 1.0944e-06, 1.441e-08, -1.1429e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
