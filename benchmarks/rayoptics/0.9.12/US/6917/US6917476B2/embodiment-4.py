"""Zoom lens, 5 elements, 8 to 24.03 mm, f/2.7 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d9, d15
    1: (17.29, 4.92, -0.001345),
    2: (9.04, 8.97, -0.00072),
    3: (2.0, 19.37, -0.012634),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.8427e-05, -1.6679e-06, 4.3529e-08),
    4: (0.0, -0.0002387, -6.2834e-07, 0.0),
    6: (0.0, -0.00011983, -2.584e-06, 0.0),
    8: (0.0, -0.00045509, -8.646e-06, 1.636e-07),
}  # fmt: skip


def rows(d4, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (35.725, 0.9, 1.83481),  # 1
        (7.646, 2.17, None),
        (13.231, 2.4, 1.84666),
        (25.272, d4, None),
        (0.0, 0.7, None),  # 5
        (7.11, 2.5, 1.7725),
        (-28.219, 0.2, None),
        (18.266, 3.5, 1.92286),
        (4.88, d9, None),
        (30.098, 2.8, 1.6968),  # 10
        (-21.514, 2.95, None),
        (0.0, 1.51, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, d15, None),  # 15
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
