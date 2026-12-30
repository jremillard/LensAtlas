"""Zoom lens, 6 elements, 10 to 30 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d6, d13
    1: (1.7, 25.566, 8.555422),
    2: (26.873, 0.4, 8.541752),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0013282, -2.0372e-06, -9.9698e-07),
}  # fmt: skip


def rows(d4, d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (21.167, 1.5, 1.84666),  # 1
        (16.2412, 0.28, None),
        (16.9111, 4.3, 1.62041),
        (52.8897, d4, None),
        (1632.099, 1.4, 1.62041),  # 5
        (13.4075, d6, None),
        (7.3872, 3.0, 1.7725),
        (-102.5191, 1.0, None),
        (0.0, 1.8511, None),
        (-8.229, 1.0, 1.84666),  # 10
        (19.1492, 0.7, None),
        (-22.7118, 1.8, 1.7725),
        (-5.7818, d13, None),  # 13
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
print(json.dumps(out))
