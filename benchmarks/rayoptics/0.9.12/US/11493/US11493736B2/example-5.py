"""Miniature camera lens, 7 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.033414, 0.031902, 0.024909, -0.039476, 0.022098, -0.0045143, 0.0, 0.0),
    2: (0.0, -0.10163, -0.097792, 0.31928, -0.30339, 0.14506, -0.028625, 0.0, 0.0),
    3: (0.0, 0.040099, -0.089867, 0.016539, -0.0039678, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.33139, -0.23657, -0.2841, 0.45335, -0.23031, 0.042042, 0.0, 0.0),
    5: (-10.596, 0.19547, -0.43379, 0.069139, 0.37638, -0.32207, 0.083195, 0.0, 0.0),
    6: (-3.1923, -0.17605, 0.55064, -1.5548, 2.0587, -1.3415, 0.35241, 0.0, 0.0),
    7: (5.7713, 0.097298, 0.052657, 0.09319, -0.68776, 0.98317, -0.46823, 0.0, 0.0),
    8: (-99.0, 0.059234, 0.0032531, 0.28698, -0.53128, 0.6685, -0.45869, 0.0, 0.0),
    9: (2.5695, 0.043163, 0.15455, -0.25766, 0.58831, -0.74256, 0.36708, 0.0, 0.0),
    10: (2.4846, -0.36965, 1.5859, -3.2803, 4.2978, -3.0964, 0.9117, 0.0, 0.0),
    11: (21.2034, -0.5487, 1.8978, -4.0867, 5.7772, -4.8858, 2.3683, -0.66338, 0.10535),
    12: (0.2932, -0.045221, -0.067489, 0.38261, -0.72357, 0.76627, -0.43736, 0.12634, -0.01473),
    13: (-3.8427, -0.28462, 0.14643, -0.057638, 0.018207, -0.0038903, 0.00050469, -3.5638e-05, 1.0452e-06),
    14: (-5.5165, -0.12843, 0.061152, -0.02249, 0.0053509, -0.00077418, 5.9557e-05, -1.4873e-06, -3.8479e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.1719, 0.2103, 1.54),  # 1
    (2.7422, 0.01, None),
    (1.8816, 0.3769, 1.55),
    (94.2052, 0.01, None),
    (1.472, 0.21, 1.67),  # 5
    (1.1047, 0.0872, None),
    (2.8735, 0.3653, 1.54),
    (709.8965, 0.4444, None),
    (-1.8193, 0.275, 1.67),
    (-2.493, 0.0182, None),  # 10
    (-5.1934, 0.5426, 1.55),
    (-2.133, 1.0476, None),
    (3.017, 0.4585, 1.54),
    (1.3724, 0.4287, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
