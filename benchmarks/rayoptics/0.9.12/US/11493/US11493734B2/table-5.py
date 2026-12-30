"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3368, -0.013801, -0.021131, -0.0080836, 0.30206, -1.3147, 2.736236, -3.1295, 1.8843, -0.46788),
    2: (-22.9034, -0.013085, 0.18363, -1.422, 7.5544, -24.793, 50.43902, -61.74, 41.546, -11.776),
    3: (-95.0, -0.017619, -0.19387, 3.9205, -26.37, 106.28, -269.497, 419.19, -365.4, 136.7),
    4: (0.1281, -0.028757, 1.0633, -11.246, 89.358, -445.46, 1390.582, -2638.8, 2781.1, -1247.7),
    5: (-20.4718, -0.17449, -0.13991, 1.3456, -4.1793, 8.6902, -11.91654, 10.266, -5.0531, 1.0882),
    6: (-18.8968, -0.16758, 0.032409, 0.21393, -0.3964, 0.66858, -0.8602735, 0.69044, -0.31467, 0.062505),
    7: (51.3171, -0.0078506, -0.092146, -0.057568, 0.28785, -0.40433, 0.2975801, -0.12078, 0.025465, -0.0021735),
    8: (3.543, 0.17094, -0.43328, 0.51262, -0.43779, 0.26911, -0.1147372, 0.031666, -0.0050147, 0.00034264),
    9: (-0.2024, 0.30819, -0.98215, 1.1289, -0.69044, 0.25381, -0.05813238, 0.0081635, -0.00064603, 2.2136e-05),
    10: (-5.8453, 0.058854, -0.42189, 0.42793, -0.21599, 0.06487, -0.01219899, 0.0014164, -9.3026e-05, 2.6406e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3666, 0.6889, 1.55),  # 1
    (7.7719, 0.248, None),
    (28.7599, 0.22, 1.67),
    (2.9861, 0.415, None),
    (14.17, 0.2253, 1.55),  # 5
    (13.9268, 0.7707, None),
    (12.1904, 0.6508, 1.67),
    (-9.6354, 0.4204, None),
    (-2.6042, 0.32, 1.54),
    (11.1962, 0.8608, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
