"""Zoom lens, 7 elements, 39.233 to 101.854 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.79, 6.881994),
    2: (7.97, 32.208245),
    3: (2.5, 72.985743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.58925, -7.27682e-06, -4.56851e-08, -2.43385e-09, -1.69026e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.679, 2.02, 1.54814),  # 1
        (28.694, 1.58, None),
        (-15.302, 1.5, 1.883),
        (76.84, 0.14, None),
        (93.549, 4.43, 1.51823),  # 5
        (-15.572, 0.1, None),
        (32.101, 3.64, 1.48749),
        (-20.689, 0.5, None),
        (0.0, d9, None),
        (-34.41, 2.95, 1.67003),  # 10
        (-17.687, 3.02, None),
        (-15.921, 1.5, 1.6968),
        (-129.918, 3.46, None),
        (-17.492, 1.8, 1.48749),
        (-36.622, d15, None),  # 15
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
