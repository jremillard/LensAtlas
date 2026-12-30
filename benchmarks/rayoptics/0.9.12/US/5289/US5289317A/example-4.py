"""Zoom lens, 12 elements, 36.13 to 130.6 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d24
    1: (22.81, 8.84, 12.145258),
    2: (7.15, 4.16, 39.816366),
    3: (1.27, 1.18, 77.674151),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.00504e-05, -5.8775e-08, 7.79387e-11, -5.00224e-13),
}  # fmt: skip


def rows(d6, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (54.79, 1.3, 1.7725),  # 1
        (31.74, 3.7, None),
        (-134.69, 1.3, 1.7725),
        (28.67, 0.15, None),
        (18.86, 4.0, 1.58347),  # 5
        (86.8, d6, None),
        (272.0, 2.85, 1.497),
        (-30.92, 0.16, None),
        (44.19, 3.06, 1.51742),
        (-42.15, 1.02, 1.84666),  # 10
        (-301.92, 0.15, None),
        (13.37, 2.7, 1.617),
        (31.74, 3.0, None),
        (0.0, 0.7, None),
        (-107.11, 2.04, 1.834),  # 15
        (14.89, 1.22, None),
        (31.32, 2.6, 1.62045),
        (-28.74, d18, None),
        (-41.58, 3.0, 1.5927),
        (-17.65, 3.27, None),  # 20
        (-16.61, 1.2, 1.72916),
        (-70.11, 3.27, None),
        (-15.01, 1.2, 1.48749),
        (-24.63, d24, None),  # 24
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
