"""Zoom projection lens, 12 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (-0.0039, -0.023694, 0.059007, -0.05278, -0.057817, 0.062859, 7.496e-05),
    6: (-0.5801, -0.088695, 0.085342, -0.10288, -0.052627, 0.13814, -0.057287),
    14: (0.0, -0.75105, 1.5202, -4.5495, 7.7522, 0.0, 0.0),
    15: (0.0, -0.62422, 1.4641, -3.6696, 4.4768, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4957, 0.182, 1.713),  # 1
    (1.0952, 0.4774, None),
    (-3.8819, 0.0936, 1.51633),
    (3.1649, 0.0104, None),
    (2.2711, 0.1559, 1.51007),  # 5
    (1.5854, 0.9492, None),
    (2.8617, 0.2953, 1.834),
    (-6.8726, 0.5191, None),
    (2.0155, 0.3349, 1.801),
    (-1.9491, 0.078, 1.84666),  # 10
    (4.4562, 0.8837, None),
    (1.8522, 0.1743, 1.6398),
    (-12.2936, 0.0517, None),
    (5.5962, 0.078, 1.80518),
    (1.0919, 0.1984, None),  # 15
    (-0.8811, 0.0624, 1.7495),
    (2.9919, 0.3141, 1.497),
    (-1.2026, 0.0104, None),
    (32.0898, 0.3297, 1.72916),
    (-1.3474, 0.0259, None),  # 20
    (5.4022, 0.2266, 1.713),
    (-3.6661, 0.3451, None),
    (0.0, 1.5462, 1.51633),
    (0.0, 0.001682, None),  # 24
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
