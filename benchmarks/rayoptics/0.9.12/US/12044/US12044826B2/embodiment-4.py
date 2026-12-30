"""Miniature camera lens, 5 elements, 5.12 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2421, 0.0034872, 0.0085343, -0.021075, 0.03753, -0.043258, 0.032475, -0.0161, 0.0048563, -0.00069837),
    3: (1.6307, -0.043664, 0.030848, -0.033931, 0.092855, -0.19822, 0.25042, -0.18533, 0.074496, -0.012604),
    4: (54.6708, -0.07107, 0.06435, -0.0047786, -0.034305, 0.028683, -0.0051876, -0.0064162, 0.0047864, -0.0011998),
    5: (8.336, -0.040933, 0.061456, -0.06965, 0.25299, -0.644, 0.94218, -0.79664, 0.36589, -0.070666),
    6: (-97.3288, -0.058207, -0.010036, 0.060394, -0.18133, 0.30597, -0.33145, 0.23104, -0.095599, 0.018312),
    7: (12.9965, -0.053932, -0.013775, 0.062168, -0.14098, 0.18423, -0.14678, 0.070206, -0.018547, 0.0020894),
    8: (-46.8038, 0.0071191, -0.018816, 0.010849, -0.0072176, 0.0031679, -0.00085647, 0.0001375, -1.1391e-05, 3.4621e-07),
    9: (-99.0, -0.006903, 0.0094508, -0.0063577, 0.0018703, -0.00026768, 1.4772e-05, 6.8538e-07, -1.2761e-07, 4.7025e-09),
    10: (-45.332, -0.12962, 0.040872, -0.0082904, 0.0014665, -0.00020984, 2.0765e-05, -1.2798e-06, 4.3819e-08, -6.3446e-10),
    11: (-6.321, -0.057281, 0.017706, -0.0039644, 0.00056058, -4.3163e-05, 7.5134e-07, 1.3764e-07, -9.9537e-09, 2.066e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4458, None),  # 1
    (1.9498, 0.7148, 1.55),
    (8.2074, 0.1433, None),
    (9.9354, 0.298, 1.67),
    (3.977, 0.4603, None),  # 5
    (-18.5039, 0.685, 1.57),
    (-7.5622, 0.6441, None),
    (6.0828, 0.7485, 1.55),
    (875.7136, 0.7743, None),
    (4.447, 0.6, 1.54),  # 10
    (1.5623, 0.4101, None),
    (0.0, 0.2963, 1.52),
    (0.0, 0.3653, None),  # 13
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
