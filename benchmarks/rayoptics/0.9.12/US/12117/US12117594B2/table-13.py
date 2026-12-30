"""Miniature camera lens, 7 elements, 6.27 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.8, 0.0144, -0.00697, 0.0122, -0.0121, 0.0073, -0.00267, 0.000575, -6.53e-05, 2.92e-06),
    2: (-49.9, -0.0143, -0.0165, 0.0609, -0.0795, 0.0601, -0.0279, 0.00775, -0.00118, 7.58e-05),
    3: (-23.2, -0.0182, -0.0157, 0.0421, -0.05, 0.0373, -0.0176, 0.00502, -0.000788, 5.19e-05),
    4: (-8.24, -0.00248, -0.0259, 0.0493, -0.0612, 0.0506, -0.027, 0.00894, -0.00166, 0.000133),
    5: (33.7, -0.0033, -0.0235, 0.0389, -0.0529, 0.0458, -0.0254, 0.00872, -0.00169, 0.000141),
    6: (85.4, -0.0245, 0.0161, -0.0256, 0.0197, -0.00933, 0.00263, -0.000365, 5.69e-06, 2.86e-06),
    7: (54.5, -0.0703, 0.0656, -0.0815, 0.0691, -0.0389, 0.0145, -0.00344, 0.000464, -2.69e-05),
    8: (27.3, -0.0671, 0.0563, -0.0497, 0.0298, -0.0116, 0.00298, -0.000483, 4.51e-05, -1.83e-06),
    9: (-13.5, -0.0307, 0.0349, -0.0233, 0.00934, -0.00246, 0.000435, -5.01e-05, 3.4e-06, -1.03e-07),
    10: (-0.839, -0.00164, 0.00411, -0.00324, 0.000861, -7.11e-05, -1.42e-05, 4.66e-06, -5.05e-07, 1.97e-08),
    11: (-13.7, 0.0369, -0.0181, 0.00398, -0.000642, 6.09e-05, -4.53e-07, -5.54e-07, 5.23e-08, -1.54e-09),
    12: (7.99, 0.0365, -0.0153, 0.00289, -0.00037, 3.47e-05, -2.33e-06, 9.96e-08, -2.14e-09, 1.29e-11),
    13: (-32.3, -0.0408, 0.000402, 0.00118, -0.000125, -5.11e-06, 1.8e-06, -1.38e-07, 4.74e-09, -6.33e-11),
    14: (-4.31, -0.0334, 0.00648, -0.00108, 0.000141, -1.26e-05, 7.21e-07, -2.53e-08, 4.97e-10, -4.2e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2874, 0.8936, 1.55),  # 1
    (6.9676, 0.0513, None),
    (4.6451, 0.3237, 1.67),
    (4.5158, 0.4666, None),
    (24.0519, 0.6887, 1.54),  # 5
    (-22.5089, 0.3585, None),
    (-15.9215, 0.5426, 1.67),
    (18.8966, 0.5323, None),
    (33.4683, 1.0, 1.55),
    (-4.6811, 0.1, None),  # 10
    (6.3729, 0.8353, 1.54),
    (11.9063, 0.9094, None),
    (4.4381, 0.6, 1.54),
    (1.7622, 0.5414, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5465, None),  # 16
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
