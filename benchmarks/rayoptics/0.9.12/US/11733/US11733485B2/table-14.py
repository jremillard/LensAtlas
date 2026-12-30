"""Miniature camera lens, 4 elements, 1.76 mm, f/1.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.089  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-5.8981, 0.25863, -0.34361, -0.70717, 3.1851, -6.8448, 4.5494, 0.0, 0.0),
    2: (-7.2355, 0.55187, -3.8917, 8.7584, -9.4786, 4.0313, 0.074306, 0.0, 0.0),
    3: (-17.2114, 0.074444, -1.8975, 5.1715, -2.3454, -4.9471, 4.8943, 0.0, 0.0),
    4: (-82.1997, -0.51466, 1.9198, -4.0834, 12.217, -19.795, 10.624, 0.0, 0.0),
    6: (-5.3278, -0.21968, 3.0234, -11.097, 28.743, -42.513, 24.901, 0.0, 0.0),
    7: (-7.6711, -0.42346, 2.9039, -8.719, 16.732, -18.248, 8.3072, 0.0, 0.0),
    8: (-3.5931, 0.38011, -1.0529, 2.1884, -5.0681, 9.5645, -12.014, 8.5363, -2.5626),
    9: (-1.7162, -0.34124, 1.2911, -4.224, 8.3728, -10.425, 7.7117, -2.9004, 0.3583),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2839, 0.786, 1.54),  # 1
    (-1.4398, 0.03, None),
    (-1.8658, 0.28, 1.66),
    (-11.2227, 0.03, None),
    (0.0, 0.2258, None),  # 5
    (-0.5284, 0.29, 1.66),
    (-0.9175, 0.03, None),
    (0.5596, 0.556, 1.54),
    (0.7358, 0.6989, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 2.7934, None),  # 11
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
