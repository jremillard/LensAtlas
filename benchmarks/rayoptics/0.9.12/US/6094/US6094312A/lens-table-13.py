"""Zoom lens, 14 elements, 1 to 19.87 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d29
    1: (0.22, 6.68, 0.53, 2.54, 1.021127),
    2: (5.2, 1.7, 2.34, 0.73, 1.022989),
    3: (6.61, 0.29, 0.38, 2.69, 1.016321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-0.471958, -6.66698e-05, 0.000153449, 7.2436e-05, -5.52728e-05),
}  # fmt: skip


def rows(d6, d12, d18, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (14.16, 0.29, 1.846659),  # 1
        (7.259, 0.17, None),
        (10.317, 0.71, 1.603112),
        (-67.467, 0.05, None),
        (5.595, 0.91, 1.603112),  # 5
        (59.378, d6, None),
        (12.01, 0.15, 1.882997),
        (1.485, 0.53, None),
        (-2.113, 0.15, 1.804),
        (6.321, 0.21, None),  # 10
        (5.644, 0.44, 1.846659),
        (-5.644, d12, None),
        (0.0, 0.32, None),
        (24.83, 0.64, 1.719995),
        (-5.022, 0.05, None),  # 15
        (6.669, 1.18, 1.719995),
        (-2.456, 0.17, 1.846659),
        (-9.449, d18, None),
        (-3.27, 0.49, 1.846659),
        (-2.059, 0.17, 1.603112),  # 20
        (5.687, d21, None),
        (9.12, 0.74, 1.583126),
        (-3.899, 0.05, None),
        (2.953, 0.15, 1.846659),
        (1.507, 0.02, None),  # 25
        (1.544, 0.98, 1.518229),
        (26.939, 0.49, None),
        (0.0, 1.07, 1.51633),
        (0.0, d29, None),  # 29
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
