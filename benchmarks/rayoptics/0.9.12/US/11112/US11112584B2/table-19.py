"""Miniature camera lens, 6 elements, 5.06 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.251, 0.41729, -0.60072, 1.2598, -1.9951, 1.8297, -0.0076431, -1.8445, 1.7291, -0.52854),
    2: (-15.077, -0.059902, 0.27269, -1.2241, 4.6967, -11.055, 15.439, -12.025, 4.3081, -0.33573),
    3: (99.0, -0.12327, 0.36564, 0.14514, -1.3256, -1.5091, 18.089, -44.707, 49.102, -20.91),
    4: (2.0904, -0.063501, 1.0513, -7.1243, 55.55, -281.61, 903.13, -1773.0, 1948.0, -917.98),
    5: (56.2251, -0.18212, 0.11209, 1.0767, -6.0259, 22.437, -52.286, 72.002, -53.637, 16.693),
    6: (-92.0265, -0.16491, 0.3263, -1.1371, 5.3115, -15.665, 29.74, -35.34, 23.594, -6.696),
    7: (99.0, -0.028536, -0.29795, 0.77049, -1.2222, 1.2517, -0.79618, 0.30536, -0.065222, 0.0059811),
    8: (-0.3197, 0.26581, -1.0126, 1.6092, -1.4657, 0.78021, -0.23387, 0.035044, -0.0015781, -9.4154e-05),
    9: (-1.258, 0.50875, -1.4418, 2.1597, -1.9236, 1.0235, -0.31535, 0.050679, -0.0028755, -9.252e-05),
    10: (-46.5903, 0.069947, -0.0033203, -0.14995, 0.1868, -0.11864, 0.04465, -0.009941, 0.0012043, -6.1007e-05),
    11: (-4.1866, -0.12007, 0.52665, -0.89675, 0.78275, -0.40383, 0.12778, -0.024347, 0.0025658, -0.000115),
    12: (48.5845, -0.12881, 0.26322, -0.34318, 0.2406, -0.099945, 0.025624, -0.0040092, 0.00035262, -1.3391e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2376, 0.6575, 1.55),  # 1
    (5.4074, 0.1688, None),
    (10.2876, 0.22, 1.67),
    (2.5282, 0.2814, None),
    (24.9043, 0.26, 1.55),  # 5
    (34.8772, 0.6813, None),
    (-26.4672, 0.604, 1.64),
    (-3.6136, 0.1177, None),
    (-1.8958, 0.24, 1.55),
    (-3.8142, 0.3186, None),  # 10
    (-3.3756, 0.33, 1.54),
    (403.0474, 0.0915, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5485, None),  # 14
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
