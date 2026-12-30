"""Miniature camera lens, 5 elements, 3.86 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3038393, -0.06024145, 0.6690535, -2.692968, 6.367578, -8.615689, 6.267278, -1.91, 0.0, 0.0),
    3: (0.0, -0.1325889, 0.3237328, -0.935881, 2.288232, -2.996831, 1.691803, -0.3154614, 0.0, 0.0),
    4: (-8.269059, -0.1643777, 0.4765472, -0.5033036, 0.5494091, -0.2017872, -0.6117702, 0.5440036, 0.0, 0.0),
    5: (-3.761383, 0.02836835, -0.3011491, 4.032279, -14.6741, 30.31211, -33.73969, 16.29804, 0.0, 0.0),
    6: (0.0, 0.00958981, -3.365808, 29.16525, -154.5314, 516.0972, -1088.768, 1405.166, -1010.492, 308.5),
    7: (0.0, -0.2077573, 0.6503287, -3.969239, 13.89328, -29.24138, 38.06304, -29.59642, 12.51031, -2.206747),
    8: (0.0, 0.01188154, -0.2776883, 0.5041854, -0.6513327, 0.6744085, -0.4458442, 0.1698094, -0.03419341, 0.002836214),
    9: (-7.498539, -0.2988542, 0.5716588, -1.034195, 1.266817, -0.9264902, 0.4055453, -0.1045649, 0.01464379, -0.0008586772),
    10: (-0.8322344, -0.08770013, -0.08810056, 0.1950804, -0.1357825, 0.05116958, -0.01153711, 0.001559507, -0.000116897, 3.741954e-06),
    11: (-8.10848, -0.1385028, 0.07321331, -0.02643958, 0.005385339, -0.0001421085, -0.0002235068, 5.459517e-05, -5.314718e-06, 1.908829e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4224, None),  # 1
    (1.2185, 0.6068, 1.544),
    (4.1789, 0.081, None),
    (7.3956, 0.2058, 1.671),
    (3.1132, 0.3163, None),  # 5
    (0.0, 0.2923, 1.661),
    (0.0, 0.4177, None),
    (-3.1765, 0.6512, 1.544),
    (-1.1894, 0.3249, None),
    (-5.7306, 0.4, 1.535),  # 10
    (1.66, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.5073, None),  # 13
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
