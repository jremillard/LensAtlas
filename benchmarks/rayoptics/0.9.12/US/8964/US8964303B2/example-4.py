"""Zoom lens, 10 elements, 2.71 to 135.42 mm, f/1.85 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.14  # no value depends on it

POSITIONS = {  # d5, d11, d15, d18
    1: (0.72, 30.44, 10.03, 8.73),
    2: (24.52, 6.63, 2.76, 16.0),
    3: (29.05, 2.1, 16.63, 2.13),
}

ASPHERES = {  # surface: K, A4
    15: (-3.16607, 9.93502e-05),
}  # fmt: skip


def rows(d5, d11, d15, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (42.179, 1.5, 1.84666),  # 1
        (25.274, 4.57, 1.59282),
        (-32112.229, 0.17, None),
        (25.339, 2.35, 1.713),
        (57.594, d5, None),  # 5
        (52.203, 0.6, 1.883),
        (4.873, 3.08, None),
        (-18.143, 0.6, 1.804),
        (13.993, 0.5, None),
        (10.792, 1.55, 1.95906),  # 10
        (46.06, d11, None),
        (0.0, 0.68, None),
        (12.9, 0.83, 2.0033),
        (10.182, 2.69, 1.4971),
        (-27.582, d15, None),  # 15
        (9.961, 0.6, 2.0033),
        (6.685, 2.67, 1.48749),
        (-18.101, d18, None),
        (0.0, 1.63, 1.51633),
        (0.0, 1.0, None),  # 20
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
