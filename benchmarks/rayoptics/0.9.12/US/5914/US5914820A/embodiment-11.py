"""Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (3.0, 24.411, 20.0, 9.906814),
    2: (20.745, 12.18, 26.0, 9.906524),
    3: (42.387, 2.5, 32.0, 9.90617),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.1771e-06, -1.5279e-11, -5.7687e-13),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (490.314, 3.0, 1.62041),  # 1
        (52.502, 8.0, None),
        (123.723, 2.5, 1.62041),
        (46.378, 4.0, None),
        (69.6, 8.0, 1.5834),  # 5
        (-8645.285, d6, None),
        (55.285, 5.0, 1.62041),
        (630.716, 3.0, None),
        (77.736, 3.0, 1.80518),
        (35.712, 2.0, None),  # 10
        (40.82, 5.0, 1.62041),
        (-200.843, d12, None),
        (56.681, 6.0, 1.80518),
        (90.76, 5.0, None),
        (-767.483, 3.0, 1.7856),  # 15
        (49.998, d16, None),
        (-209.96, 2.5, 1.80518),
        (130.313, 4.0, None),
        (-5033.979, 8.0, 1.62041),
        (-55.834, 0.1, None),  # 20
        (116.193, 7.0, 1.62041),
        (-522.272, 0.1, None),
        (54.492, 7.0, 1.62041),
        (120.748, 5.0, None),
        (0.0, 40.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
