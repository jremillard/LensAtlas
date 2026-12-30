"""Miniature camera lens, 6 elements, 5.18 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.17814, -0.0075874, 0.034165, -0.064169, 0.066278, -0.030655, 0.0041902, -1.9543e-12),
    3: (-1.0, -0.044785, 0.096347, -0.12719, 0.11542, -0.060813, 0.011196, 4.8779e-13),
    4: (-60.307, -0.11688, 0.18407, -0.18694, 0.13302, -0.064955, 0.014315, -1.6133e-13),
    5: (-17.938, 0.01213, 0.019892, 0.00085426, -0.0070745, 0.0013495, 0.0039423, 3.5336e-14),
    6: (-72.325, -0.013549, 0.02397, -0.090145, 0.16268, -0.16548, 0.089246, -0.0186),
    7: (-1.0, -0.029098, 0.050959, -0.095656, 0.094782, -0.053333, 0.016231, -0.0019306),
    8: (-0.038842, 0.0051554, 0.11284, -0.23066, 0.20018, -0.089692, 0.021119, -0.0021274),
    9: (-8.479, 0.0097773, -0.022563, -0.013344, 0.016404, -0.0020323, -0.0010314, 0.00020691),
    10: (-10.0, 0.077844, -0.16414, 0.12811, -0.07727, 0.030614, -0.0068767, 0.00065014),
    11: (-9.9854, 0.051195, -0.069843, 0.028163, -0.0065026, 0.00085803, -5.8931e-05, 1.5213e-06),
    12: (-1.2882, -0.1252, 0.02704, 0.00020719, -0.00090988, 0.00015149, -1.0741e-05, 2.9084e-07),
    13: (-2.05, -0.10474, 0.032549, -0.0083045, 0.0014127, -0.00014371, 7.9781e-06, -1.8705e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.332, None),  # 1
    (1.869, 0.543, 1.544),
    (11.725, 0.163, None),
    (6.394, 0.3, 1.639),
    (2.402, 0.243, None),  # 5
    (6.286, 1.19, 1.544),
    (-13.576, 0.372, None),
    (-2.764, 0.326, 1.639),
    (-2.82, 0.037, None),
    (2.399, 0.333, 1.544),  # 10
    (2.145, 0.669, None),
    (7.702, 0.744, 1.53),
    (2.528, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.391, None),  # 15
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
