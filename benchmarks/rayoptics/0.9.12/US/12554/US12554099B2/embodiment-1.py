"""US12554099B2/embodiment-1: miniature camera lens, 11 elements, 6.35 mm, f/1.85. RayOptics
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
EPD = 6.35 / 1.85
HALF_FIELD = 44.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.543, None),  # 1: stop
    (2.88, 0.304, (1.566, 37.4)),
    (2.977, 0.065, None),
    (3.281, 0.823, (1.544, 56)),
    (40.287, 0.03, None),  # 5
    (45.989, 0.301, (1.614, 26)),
    (9.431, 0.383, None),
    (27.922, 0.32, (1.686, 18.4)),
    (13.2, 0.05, None),
    (103.229, 0.391, (1.65, 21.8)),  # 10
    (33.403, 0.05, None),
    (31.381, 0.745, (1.544, 56)),
    (-8.069, 0.06, None),
    (-6.561, 0.321, (1.544, 56)),
    (-15.619, -0.331, None),  # 15
    (0.0, 0.372, None),
    (21.545, 0.483, (1.544, 56)),
    (155.666, 0.315, None),
    (13.462, 0.44, (1.566, 37.4)),
    (8.276, 0.112, None),  # 20
    (2.399, 0.592, (1.544, 56)),
    (3.905, 1.564, None),
    (-9.233, 0.5, (1.544, 56)),
    (6.985, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 25
    (0.0, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.051058, 5.8799e-03, -8.4031e-03, 6.0044e-03, -1.9267e-03, 2.0378e-04, 0.0, 0.0, 0.0, 0.0),
    3: (-0.024946, 1.6518e-02, -2.6482e-02, 1.6673e-02, -4.229e-03, 3.516e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-0.77148, 1.846e-02, -3.8066e-02, 3.881e-02, -2.3715e-02, 9.2707e-03, -1.994e-03, 1.7342e-04, 0.0, 0.0),
    5: (99.0, -1.8802e-02, -3.7932e-03, 4.7613e-02, -5.4101e-02, 2.7436e-02, -6.5635e-03, 5.9973e-04, 0.0, 0.0),
    6: (71.369, -2.1642e-02, 1.8767e-02, 1.5759e-02, -3.1141e-02, 1.7902e-02, -4.4313e-03, 4.082e-04, 0.0, 0.0),
    7: (3.4204, -5.7701e-03, 2.2464e-03, 2.9714e-04, -4.4084e-03, 2.3683e-03, -3.3725e-04, 0.0, 0.0, 0.0),
    8: (17.454, -2.1487e-02, -2.6349e-02, 3.7268e-02, -3.2426e-02, 1.5362e-02, -3.5024e-03, 2.9747e-04, 0.0, 0.0),
    9: (28.891, 2.3264e-02, -1.2416e-01, 1.8049e-01, -1.5795e-01, 8.2259e-02, -2.4463e-02, 3.8299e-03, -2.4489e-04, 0.0),
    10: (90.086, 3.7239e-02, -9.1224e-02, 1.2431e-01, -1.0499e-01, 5.3084e-02, -1.5472e-02, 2.3918e-03, -1.5181e-04, 0.0),
    11: (31.721, -9.4173e-04, 6.5001e-03, -1.0091e-02, 1.0002e-02, -6.1196e-03, 2.2721e-03, -4.9814e-04, 5.9279e-05, -2.9581e-06),
    12: (0.0, -3.1004e-03, 6.9087e-03, -1.017e-02, 9.7411e-03, -5.7933e-03, 2.0739e-03, -4.3628e-04, 4.9843e-05, -2.3826e-06),
    13: (-0.22495, -2.9042e-02, 1.1508e-01, -1.6915e-01, 1.2456e-01, -5.2311e-02, 1.3077e-02, -1.9156e-03, 1.4991e-04, -4.7196e-06),
    14: (-9.1467, -5.6778e-02, 2.0318e-01, -2.8271e-01, 2.0432e-01, -8.6561e-02, 2.2408e-02, -3.4978e-03, 3.0263e-04, -1.1128e-05),
    15: (37.022, -4.5056e-02, 1.3026e-01, -1.5216e-01, 9.4342e-02, -3.5754e-02, 8.5634e-03, -1.2673e-03, 1.0573e-04, -3.7837e-06),
    17: (27.77, -2.6103e-02, 5.2828e-02, -5.6395e-02, 3.1163e-02, -1.0662e-02, 2.2918e-03, -2.9646e-04, 2.0938e-05, -6.1819e-07),
    18: (-1.0, -8.6016e-03, -5.9357e-03, 3.8303e-03, -1.136e-03, 1.8924e-05, 6.1372e-05, -1.2878e-05, 1.0386e-06, -3.018e-08),
    19: (-47.019, 3.542e-02, -2.2873e-02, 3.899e-03, 1.0368e-03, -7.3948e-04, 1.8086e-04, -2.3183e-05, 1.5448e-06, -4.2007e-08),
    20: (-4.81, 2.377e-02, -2.3808e-02, 8.2177e-03, -1.7796e-03, 2.3999e-04, -1.9053e-05, 8.1498e-07, -1.5024e-08, 3.6696e-11),
    21: (-1.1986, -3.0509e-02, 1.4436e-03, -3.9213e-04, 8.044e-05, -1.0296e-05, 9.6585e-07, -5.4492e-08, 1.5216e-09, -1.575e-11),
    22: (-8.3843, -4.3547e-04, -2.2401e-03, -4.5585e-04, 2.761e-04, -5.1131e-05, 5.0697e-06, -2.8913e-07, 8.9473e-09, -1.1638e-10),
    23: (1.3821, -4.6921e-02, 3.4155e-03, 6.2691e-04, -1.2142e-04, 9.0123e-06, -3.4734e-07, 6.6209e-09, -3.7402e-11, -3.2738e-13),
    24: (-0.19329, -2.122e-02, -3.4045e-04, 6.089e-04, -9.857e-05, 8.2204e-06, -4.1063e-07, 1.243e-08, -2.1073e-10, 1.5334e-12),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 17,
    9: 19,
    10: 21,
    11: 23,
}  # number: front surface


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
