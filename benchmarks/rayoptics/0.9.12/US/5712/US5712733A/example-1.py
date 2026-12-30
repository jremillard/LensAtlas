"""Zoom lens, 10 elements, 1 to 11.79 mm, f/1.75 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d22
    1: (0.25, 5.07, 1.35, 1.437145),
    2: (3.97, 1.34, 0.58, 2.200248),
    3: (5.02, 0.29, 1.29, 1.502859),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-2.665, 0.002204, -0.01764, 0.01281, -0.007496),
}  # fmt: skip


def rows(d5, d11, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12.219, 0.32, 1.84666),  # 1
        (6.369, 1.45, 1.603112),
        (-56.853, 0.05, None),
        (5.248, 0.76, 1.712995),
        (12.888, d5, None),  # 5
        (8.437, 0.15, 1.882997),
        (1.611, 0.66, None),
        (-2.933, 0.15, 1.772499),
        (2.775, 0.21, None),
        (3.405, 0.45, 1.84666),  # 10
        (-16.437, d11, None),
        (0.0, 0.77, None),
        (3.368, 0.95, 1.603112),
        (-6.882, 0.14, None),
        (-2.678, 0.25, 1.804),  # 15
        (-3.635, d16, None),
        (2.845, 0.15, 1.84666),
        (1.518, 0.05, None),
        (1.661, 1.0, 1.583126),
        (-4.408, 0.75, None),  # 20
        (0.0, 0.87, 1.51633),
        (0.0, d22, None),  # 22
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
