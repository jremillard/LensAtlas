"""Miniature camera lens, 3 elements, 4.61 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-21.3341, 0.0, -0.15402, 0.0, 0.012227, 0.0, 0.0015459, 0.0, 0.00057028),
    4: (-5.2501, 0.0, -0.12598, 0.0, 0.0083915, 0.0, -0.00069724, 0.0, -8.6252e-05),
    5: (-1.3226, 0.038334, -0.07387, -0.0098368, -0.011375, 0.0096096, -0.000482, 0.0027109, -0.0013076),
    6: (-0.912636, 0.023908, -0.17334, 0.072578, -0.00094077, -0.013384, 0.0059379, -0.00078053, -3.8229e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.9426, 1.5, 1.755),  # 1
    (12.3796, 0.9, None),
    (-2.4009, 1.3, 1.50869),
    (-1.3816, 0.1, None),
    (2.8112, 0.75, 1.50869),  # 5
    (1.5705, 1.78, None),
    (0.0, 0.8, 1.5168),
    (0.0, 0.018351, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
