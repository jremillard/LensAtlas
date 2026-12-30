"""Miniature camera lens, 6 elements, 5.48 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.3704, -0.0041181, -0.0067713, 0.01413, -0.020997, 0.01615, -0.0059717, 6.6527e-05, 0.0006139, -0.00013952),
    3: (-55.766, -0.01377, 0.024185, -0.049866, 0.099059, -0.12684, 0.098519, -0.045545, 0.011543, -0.0012357),
    4: (98.9809, -0.032062, 0.067553, -0.074279, 0.10998, -0.14549, 0.12706, -0.066305, 0.018862, -0.0022376),
    5: (10.5248, -0.010881, 0.047929, -0.00026113, -0.054241, 0.091844, -0.096911, 0.074282, -0.035095, 0.0074807),
    6: (-6.2866, -0.10624, 0.12893, -0.37459, 0.74099, -1.0189, 0.91626, -0.51257, 0.16039, -0.021097),
    7: (0.0, -0.11926, 0.12589, -0.25207, 0.36739, -0.38862, 0.27397, -0.12084, 0.030008, -0.0031264),
    8: (-63.0406, -0.1189, 0.080098, -0.060893, 0.041286, -0.019322, 0.0026167, 0.0023245, -0.0011385, 0.00015191),
    9: (46.5275, -0.11574, 0.0504, -0.015963, 0.00035916, 0.0038049, -0.002046, 0.00050635, -6.938e-05, 4.5786e-06),
    10: (-99.0, -0.016473, -0.022702, 0.020255, -0.011293, 0.0044494, -0.0012661, 0.00023384, -2.3668e-05, 9.7483e-07),
    11: (-43.1581, -0.067228, 0.041071, -0.028195, 0.017326, -0.0070157, 0.0017231, -0.00024833, 1.936e-05, -6.3061e-07),
    12: (-24.9104, -0.2395, 0.11905, -0.034199, 0.0065243, -0.00084316, 7.2758e-05, -4.0086e-06, 1.2744e-07, -1.7786e-09),
    13: (-9.643, -0.093248, 0.038392, -0.010206, 0.0018448, -0.00023365, 2.0411e-05, -1.1709e-06, 3.9624e-08, -5.9571e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7047, None),  # 1
    (1.9211, 0.9014, 1.55),
    (8.172, 0.1345, None),
    (119.3709, 0.2704, 1.67),
    (6.559, 0.451, None),  # 5
    (7.696, 0.2792, 1.62),
    (6.1455, 0.2883, None),
    (14.498, 0.3204, 1.67),
    (16.9539, 0.5241, None),
    (9.5579, 0.5469, 1.55),  # 10
    (-4.5167, 0.7405, None),
    (14.0784, 0.5001, 1.54),
    (1.7522, 0.7069, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2262, None),  # 15
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
