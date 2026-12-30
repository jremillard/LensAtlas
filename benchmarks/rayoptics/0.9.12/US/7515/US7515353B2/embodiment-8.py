"""Zoom lens, 12 elements, 4.83 to 46.54 mm, f/1.85 to 2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d25
    1: (0.6, 17.84, 4.01, 3.47, 2.044892),
    2: (9.19, 9.25, 1.97, 5.5, 2.050402),
    3: (17.78, 0.66, 6.26, 1.21, 2.044621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.200416, -0.000178751, -1.60758e-06, -7.35439e-09, -2.91408e-10),
}  # fmt: skip


def rows(d5, d11, d18, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (39.217, 1.05, 1.84666),  # 1
        (20.995, 4.15, 1.60311),
        (-3616.704, 0.18, None),
        (20.082, 2.7, 1.6968),
        (64.641, d5, None),  # 5
        (45.215, 0.6, 2.0),
        (6.105, 2.0, None),
        (-17.564, 0.65, 1.48749),
        (15.046, 1.0, None),
        (11.788, 1.4, 1.94595),  # 10
        (27.758, d11, None),
        (8.873, 2.25, 1.6935),
        (57.403, 1.26, None),
        (0.0, 2.15, None),
        (24.703, 0.65, 1.84666),  # 15
        (8.465, 0.6, None),
        (30.758, 1.25, 1.6968),
        (-27.998, d18, None),
        (11.714, 2.3, 1.7725),
        (-16.115, 0.55, 1.80809),  # 20
        (1742.763, d21, None),
        (39.162, 1.1, 1.48749),
        (79.13, 1.0, None),
        (0.0, 2.4, 1.51633),
        (0.0, d25, None),  # 25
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
