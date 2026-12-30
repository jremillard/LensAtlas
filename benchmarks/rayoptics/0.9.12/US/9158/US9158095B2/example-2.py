"""Miniature camera lens, 5 elements, 3.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (10.0, 0.0289, 0.0762, -0.143, 0.174),
    5: (10.0, -0.0248, -0.026, 0.0121, -0.0184),
    8: (-4.839, 0.0156, -0.0513, 0.0277, -0.00536),
    9: (-3.163, -0.0457, -0.0812, 0.0684, -0.0137),
    10: (-10.0, 0.0434, -0.0464, 0.0123, -0.00116),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.374, 0.6, 1.51),  # 1
    (0.0, 0.5, 1.52),
    (0.0, 0.11, 1.6),
    (3.902, 0.649, None),
    (14.528, 0.156, 1.6),  # 5
    (0.0, 0.418, 1.52),
    (0.0, 0.5, 1.6),
    (-2.868, 0.435, None),
    (-1.251, 0.7, 1.59),
    (-15.033, 0.25, None),  # 10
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
