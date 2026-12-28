"""US10310234B1/embodiment-3: miniature camera lens, 7 elements, 3.886 mm, f/2.05. RayOptics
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
EPD = 3.886 / 2.05
HALF_FIELD = 37.795

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (8.01, 0.21, (1.6613, 20.37)),
    (4.21, 0.05, None),
    (2.261, 0.831, (1.5352, 56.09)),
    (-5.646, 0.03, None),  # 5
    (2.696, 0.21, (1.6713, 19.24)),
    (2.244, 0.69, None),
    (6.912, 0.234, (1.6713, 19.24)),
    (3.765, 0.421, None),
    (-7.032, 0.693, (1.7725, 49.5)),  # 10
    (-1.286, 0.02, None),
    (-12.911, 0.21, (1.5352, 56.09)),
    (56.081, 0.254, None),
    (-4.672, 0.402, (1.5388, 56.07)),
    (1.417, 0.407, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.2387e-02, 2.8879e-02, 9.7242e-03, 1.0819e-02, -8.2435e-02, 9.2439e-02, -3.3052e-02),
    3: (-53.769, -6.1446e-02, 5.1139e-02, 5.6275e-02, -1.7211e-01, 1.2577e-01, -3.5942e-03, -2.3098e-02),
    4: (-13.236, 4.1675e-02, -7.7561e-03, 7.6823e-03, -2.8244e-02, -6.4844e-02, 1.1863e-01, -5.8769e-02),
    5: (-36.903, -5.5855e-02, -4.9961e-02, 1.3132e-01, -1.415e-01, 6.5706e-03, 6.7598e-02, -3.0938e-02),
    6: (0.0, -8.3607e-02, -2.7602e-02, 1.0418e-01, -8.1198e-02, -2.9572e-02, 6.7662e-02, -2.4195e-02),
    7: (0.0, -8.5282e-02, -1.7341e-02, 4.5079e-02, -2.3423e-02, -3.6522e-02, 4.1318e-02, -1.2653e-02),
    8: (20.763, -1.7661e-01, -2.2136e-02, -1.1673e-02, 1.3684e-02, 4.9783e-03, -2.6571e-02, 1.3938e-02),
    9: (-8.8661, -1.1906e-01, 6.473e-05, -1.155e-03, -4.0844e-04, 1.6302e-03, -6.9913e-04, 7.2799e-04),
    10: (13.206, 1.8054e-02, 1.3855e-02, -8.2519e-03, -1.3138e-05, 7.8891e-04, 3.6018e-06, -6.7641e-05),
    11: (-4.2291, -4.8477e-02, 2.9813e-02, -1.0243e-03, -6.2215e-04, -1.55e-04, -3.5569e-05, 1.1551e-05),
    12: (0.0, -1.8947e-02, 3.5452e-04, 1.4794e-04, -2.2958e-04, 1.5059e-05, 7.3363e-06, -5.1621e-09),
    13: (451.87, -2.4227e-02, -1.5754e-04, -1.2586e-04, 4.7671e-06, 3.1265e-06, 7.1723e-07, 1.2211e-07),
    14: (0.0, -1.3255e-02, 1.2954e-03, 2.719e-04, 1.8748e-05, -1.1014e-07, -1.2256e-07, -5.4001e-08),
    15: (-10.683, -3.0906e-02, 5.2587e-03, -4.5861e-04, -1.269e-05, 3.2725e-07, 3.5719e-07, -3.6743e-09),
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
