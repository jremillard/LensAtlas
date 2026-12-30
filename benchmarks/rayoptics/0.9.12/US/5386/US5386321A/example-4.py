"""Zoom lens, 5 elements, 39.1 to 58.2 mm, f/4.8 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (8.4864, 12.016363),
    2: (5.5804, 20.619998),
    3: (3.2, 31.104511),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.2414, 0.00013474, 5.924e-07, 7.5852e-10, 3.1983e-10),
    7: (0.0, 8.0691e-05, 7.4704e-08, 1.3882e-08, 0.0),
    8: (-2.1257, -6.6285e-05, 6.5601e-07, -4.5874e-08, 4.0598e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (54.7616, 2.0, 1.49216),  # 1
        (52.9242, 1.999, None),
        (72.9627, 1.6, 1.5927),
        (17.5841, 9.104, 1.48749),
        (-12.469, 0.8, None),  # 5
        (0.0, d6, None),
        (-30.5323, 3.085, 1.49216),
        (-24.0804, 4.922, None),
        (-8.071, 1.886, 1.48749),
        (-32.6435, d10, None),  # 10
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
