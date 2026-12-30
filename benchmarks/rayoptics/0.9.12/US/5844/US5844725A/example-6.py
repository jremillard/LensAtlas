"""Zoom lens, 8 elements, 29.01 to 77.73 mm, f/5.7 to 9.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (12.38, 6.443177),
    2: (4.5, 34.480118),
    3: (2.29, 55.531262),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.0001446, 1.431e-06),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (56.22, 1.5, 1.58144),  # 1
        (-240.32, 1.49, None),
        (-16.8, 1.53, 1.7432),
        (34.4, 2.12, None),
        (109.54, 2.89, 1.48749),  # 5
        (-16.87, 0.6, None),
        (35.91, 0.9, 1.84666),
        (24.86, 3.46, 1.48749),
        (-12.3, 0.7, None),
        (0.0, d10, None),  # 10
        (-49.74, 3.71, 1.60342),
        (-14.47, 1.94, None),
        (-13.11, 1.2, 1.7725),
        (-44.17, 2.59, None),
        (-16.41, 1.3, 1.7725),  # 15
        (-76.97, d16, None),  # 16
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
