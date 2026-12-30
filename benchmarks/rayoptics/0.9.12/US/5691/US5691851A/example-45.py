"""Zoom lens, 11 elements, 29 to 101 mm, f/3.17 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d16, d20
    1: (10.18, 2.2, 2.25, 13.6, 7.950128),
    2: (5.77, 5.33, 2.11, 5.77, 28.379001),
    3: (0.92, 8.26, 0.72, 1.2, 62.400552),
}

ASPHERES = {  # surface: K, A4, A6
    16: (0.0, 3.123e-05, 4.838e-08),
    20: (0.0, -1.536e-05, 1.069e-08),
}  # fmt: skip


def rows(d4, d9, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-157.56, 1.3, 1.77249),  # 1
        (19.49, 2.61, None),
        (23.29, 2.9, 1.80518),
        (63.37, d4, None),
        (34.06, 1.0, 1.80518),  # 5
        (15.39, 3.3, 1.48749),
        (-769.72, 0.2, None),
        (19.03, 3.2, 1.48749),
        (-49.38, d9, None),
        (-22.32, 1.0, 1.71999),  # 10
        (21.42, 2.1, 1.68893),
        (-65.35, d12, None),
        (0.0, 1.5, None),
        (67.74, 1.1, 1.84665),
        (29.22, 3.9, 1.58312),  # 15
        (-19.25, d16, None),
        (-57.44, 2.2, 1.80518),
        (-33.31, 5.04, None),
        (-16.26, 1.5, 1.77249),
        (131.42, d20, None),  # 20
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
