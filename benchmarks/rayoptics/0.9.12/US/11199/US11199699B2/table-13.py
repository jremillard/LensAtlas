"""Miniature camera lens, 4 elements, 1.07 mm, f/1.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.663, 0.0021384, -0.00022186, 1.6081e-05, -7.2246e-07, 1.9544e-08, -2.9176e-10, 1.8335e-12),
    2: (-1.819, 0.049694, -0.018166, 0.010744, -0.0040936, 0.00087618, -9.6852e-05, 4.2168e-06),
    3: (0.0, 0.0030641, 0.006057, 0.0052056, -0.0064292, 0.0027779, -0.00056026, 4.2898e-05),
    4: (0.0, 0.04147, 0.054833, -0.15873, 0.37294, -0.42781, 0.24066, -0.051376),
    6: (0.5069, -0.0073072, 0.014736, -0.031459, 0.03168, -0.016989, 0.004697, -0.0005272),
    7: (-0.3625, 0.0065842, -0.010501, 0.010133, -0.0066365, 0.0023348, -0.00041229, 2.8803e-05),
    8: (-0.4314, 0.0062176, -0.0006746, 7.0277e-05, -1.1874e-05, -1.4441e-06, 8.0554e-07, -6.5654e-08),
    9: (0.0, 0.02482, -0.000431, 9.1191e-05, 0.00012726, -9.616e-05, 1.9715e-05, -1.3048e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.9708, 1.0, 1.53),  # 1
    (1.4743, 2.4927, None),
    (-321.7928, 0.559, 1.62),
    (7.354, 0.757, None),
    (0.0, 0.3126, None),  # 5
    (11.2834, 1.6928, 1.53),
    (-2.0655, 0.5199, None),
    (4.1947, 1.9998, 1.62),
    (-6.0219, 1.5488, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.2, None),  # 11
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
