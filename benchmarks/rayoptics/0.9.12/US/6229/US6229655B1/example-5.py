"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/3.18 to 4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (8.994, 1.0, 7.985607),
    2: (4.674, 3.314, 7.984983),
    3: (1.5, 6.62, 7.98374),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0013045, 1.1643e-05, 5.1406e-06),
    12: (0.0, -0.0022747, -3.6716e-06, -3.2887e-06),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (10.456, 2.128, 1.85),  # 1
        (3.87, 2.166, None),
        (16.226, 1.4, 1.5251),
        (6.827, 1.322, None),
        (8.144, 1.514, 1.8335),  # 5
        (13.791, d6, None),
        (0.0, 1.5, None),
        (5.95, 1.897, 1.74989),
        (-43.969, 1.242, None),
        (-11.144, 0.753, 1.84714),  # 10
        (10.245, 0.4, None),
        (12.59, 2.297, 1.5251),
        (-6.634, d13, None),
        (0.0, 3.4, 1.54426),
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
