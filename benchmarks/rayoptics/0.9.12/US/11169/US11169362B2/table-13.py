"""Miniature camera lens, 7 elements, 4.09 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.7616, -0.041151, 0.027407, -0.13018, 0.24893, -0.31406, 0.24889, -0.1159, 0.02873, -0.0029055),
    3: (-7.6786, 0.037422, -0.23137, 0.12643, 0.35479, -0.77309, 0.74012, -0.39648, 0.1145, -0.013883),
    4: (-1.3567, -0.092155, 0.062488, -0.32346, 1.0021, -1.4842, 1.3037, -0.69951, 0.21258, -0.028099),
    5: (-99.0, -0.15234, 0.50803, -1.2557, 2.1398, -2.3998, 1.7177, -0.73228, 0.16199, -0.013343),
    6: (3.4292, -0.19726, 0.51659, -1.1881, 2.0105, -2.2262, 1.4917, -0.51956, 0.050734, 0.010152),
    7: (-0.5073, -0.053647, 0.067228, 0.09106, -0.54615, 1.3381, -1.8924, 1.5783, -0.71029, 0.13254),
    8: (19.4102, -0.08066, 0.29174, -1.4911, 4.364, -8.031, 9.3675, -6.7394, 2.74, -0.48035),
    9: (-99.0, -0.19497, 0.41233, -1.349, 2.8443, -3.9186, 3.3695, -1.7218, 0.47511, -0.053357),
    10: (-53.2693, -0.26819, 0.52214, -1.7859, 4.2969, -6.5181, 6.1301, -3.5149, 1.1421, -0.16408),
    11: (69.1594, -0.15328, 0.10704, -0.57486, 1.4289, -1.8234, 1.3418, -0.58121, 0.13851, -0.014035),
    12: (-99.0, 0.070857, -0.18128, -0.166, 0.49373, -0.4636, 0.23678, -0.07711, 0.01676, -0.0018441),
    13: (-6.6174, 0.093212, -0.16344, -0.013479, 0.12195, -0.078871, 0.023502, -0.0036192, 0.00026223, -5.7761e-06),
    14: (-1.3112, -0.06624, -0.2406, 0.3092, -0.16249, 0.048566, -0.0089397, 0.0010095, -6.4473e-05, 1.7894e-06),
    15: (-7.1013, -0.20541, 0.13559, -0.064999, 0.024052, -0.0068083, 0.0013652, -0.00017805, 1.3382e-05, -4.3563e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.03, None),  # 1
    (1.9373, 0.3008, 1.54),
    (1.5793, 0.0395, None),
    (1.5083, 0.789, 1.55),
    (102.8755, 0.03, None),  # 5
    (4.77, 0.3, 1.67),
    (2.4924, 0.3327, None),
    (19.0679, 0.3735, 1.55),
    (18.3482, 0.1148, None),
    (12.4635, 0.3429, 1.67),  # 10
    (13.2003, 0.203, None),
    (-2593.5616, 0.5779, 1.55),
    (-1.5205, 0.3082, None),
    (-3.1883, 0.3, 1.54),
    (1.6708, 0.6052, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.1637, None),  # 17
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
