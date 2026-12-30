"""Miniature camera lens, 6 elements, 3.809 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.320323, -0.03111, 0.055353, -0.6975, 3.724033, -13.3603, 28.84932, -37.0732, 25.96609, -7.80333),
    3: (-69.4507, -0.06618, 0.182296, -2.22205, 13.02542, -46.6092, 101.4589, -130.479, 90.32053, -25.9044),
    4: (160185.3, -0.02321, 0.24574, -1.94097, 12.0113, -42.0446, 88.59152, -109.448, 72.47986, -19.7844),
    5: (3.581506, 0.027784, 0.378442, -2.8432, 16.89755, -60.1169, 134.2185, -182.999, 140.2789, -46.3259),
    6: (0.0, -0.14526, 0.157149, -1.52693, 7.562953, -28.2144, 70.64378, -107.493, 88.80859, -29.966),
    7: (-0.9717, -0.14516, -0.46842, 6.144409, -32.734, 94.66313, -163.508, 169.0924, -97.1243, 24.04349),
    8: (-8.01525, -0.31106, -0.12306, 3.90122, -16.8096, 36.82877, -47.491, 36.30361, -15.2778, 2.744677),
    9: (0.0, -0.36125, 0.042896, 1.810018, -6.8147, 12.59725, -13.6012, 8.710677, -3.0499, 0.447105),
    10: (0.0, -0.00724, -0.45039, 1.40306, -2.47258, 2.532067, -1.65723, 0.688279, -0.16129, 0.015836),
    11: (-2.67065, 0.098891, -0.35016, 0.936587, -1.35167, 1.071306, -0.49419, 0.133341, -0.0196, 0.00121),
    12: (-25.2234, -0.47114, 0.436892, -0.23837, 0.085477, -0.02041, 0.003205, -0.00032, 1.81e-05, -4.49e-07),
    13: (-10.7709, -0.20812, 0.150863, -0.07708, 0.027984, -0.00734, 0.001348, -0.000163, 1.14e-05, -3.51e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.725847, None),  # 1
    (1.343954, 0.500125, 1.5441),
    (6.56092, 0.089914, None),
    (-350.037, 0.220001, 1.6737),
    (5.26116, 0.218608, None),  # 5
    (5.232203, 0.220404, 1.5348),
    (3.785773, 0.163998, None),
    (3.17023, 0.220364, 1.67266),
    (2.967296, 0.38286, None),
    (6.553577, 0.31518, 1.53544),  # 10
    (-4.03722, 0.826781, None),
    (12.70509, 0.27918, 1.5441),
    (1.431747, 0.163917, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.438116, None),  # 15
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
