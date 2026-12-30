"""Miniature camera lens, 4 elements, 4.479 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.212184, -0.0327859, -0.0310002, -0.0172472, -0.0592294),
    3: (-4.91103, -0.212527, 0.00530936, 0.0677408, -0.0762324),
    4: (-1.68356, -0.179957, 0.227703, -0.0228509, -0.0674392),
    5: (0.137952, -0.0275881, 0.107214, -0.0334999, 0.00719586),
    6: (-68.3843, -0.0802638, -0.00279767, 0.00441503, -0.00467332),
    7: (46.7356, 0.0244993, -0.0165263, 0.00335222, -0.00037115),
    8: (-13.2376, 0.0193488, -0.00410484, 0.000539604, -2.89967e-05),
    9: (-21.0096, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.175, 1.24, 1.49171),
    (-1.755, 0.39, None),
    (-0.725, 0.7, 1.58306),
    (-2.355, 0.1, None),  # 5
    (11.104, 0.75, 1.49171),
    (-12.331, 0.1, None),
    (2.281, 1.05, 1.5247),
    (2.944, 1.67, None),  # 9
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
