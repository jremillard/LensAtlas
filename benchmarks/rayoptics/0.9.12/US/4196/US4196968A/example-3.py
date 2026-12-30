"""Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.6516, 1.499371),
    2: (0.3739, 1.673304),
    3: (0.128, 1.897908),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.0634163, 0.10939, 0.470527, -5.122549),
}  # fmt: skip


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (2.9645, 0.1546, 1.58913),  # 1
        (12.7739, 0.0041, None),
        (2.0214, 0.0488, 1.8061),
        (0.6757, 0.3091, None),
        (14.6011, 0.0529, 1.6779),  # 5
        (1.1185, 0.1737, None),
        (1.0523, 0.1114, 1.80518),
        (2.1592, d8, None),
        (1.735, 0.3063, 1.8061),
        (-8.4074, 0.0549, None),  # 10
        (0.8439, 0.1041, 1.79952),
        (3.3875, 0.0927, None),
        (-2.3504, 0.1594, 1.84666),
        (0.8386, 0.0732, None),
        (-9.5985, 0.0915, 1.51633),  # 15
        (-1.1917, 0.0041, None),
        (30.7196, 0.1301, 1.51633),
        (-0.9926, d18, None),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
