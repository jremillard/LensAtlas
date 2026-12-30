"""Zoom lens, 16 elements, 36.16 to 131.5 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d29, d31
    1: (0.95, 16.922, 7.5, 3.88, 43.804051),
    2: (13.844, 8.551, 3.791, 15.8, 43.805064),
    3: (23.55, 0.74, 1.612, 29.78, 43.806318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, 3.2055e-06, -2.4374e-08, 1.0186e-10, -1.4394e-13),
}  # fmt: skip


def rows(d5, d14, d21, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (98.383, 1.94, 1.80518),  # 1
        (49.0551, 5.6, 1.62041),
        (-671.5974, 0.15, None),
        (31.1004, 4.0, 1.497),
        (67.9099, d5, None),  # 5
        (56.0097, 1.05, 1.81554),
        (14.9031, 4.35, None),
        (-78.0215, 0.85, 1.795),
        (47.3279, 0.1, None),
        (26.053, 3.5, 1.84666),  # 10
        (-30.2545, 0.81, 1.7725),
        (-758.2806, 0.9561, None),
        (-28.0121, 0.85, 1.8503),
        (-146.5327, d14, None),
        (0.0, 1.1, None),  # 15
        (46.8087, 2.38, 1.603),
        (-44.7515, 0.15, None),
        (31.9221, 2.48, 1.50378),
        (-481.5668, 0.545, None),
        (-36.9379, 1.21, 1.80518),  # 20
        (-4984.2983, d21, None),
        (99.6608, 2.46, 1.74),
        (-67.4904, 1.0, None),
        (34.7772, 2.0, 1.80518),
        (18.7778, 2.3532, None),  # 25
        (159.326, 2.32, 1.497),
        (-50.0169, 0.5, None),
        (17.9495, 2.64, 1.48749),
        (19.7258, d29, None),
        (54.4622, 2.2, 1.49216),  # 30
        (42.3593, d31, None),  # 31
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
