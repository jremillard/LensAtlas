"""Zoom lens, 10 elements, 28.8 to 77.3 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20
    1: (40.37, 2.14, 18.91, 44.40158),
    2: (11.65, 10.74, 10.31, 52.99498),
    3: (1.03, 19.34, 1.71, 61.59225),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 4.88934e-06, -6.38115e-09, 1.53483e-10, -5.1793e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (57.039, 1.8, 1.7725),  # 1
        (23.561, 6.9, None),
        (-13365.018, 1.6, 1.7725),
        (40.913, 0.1, None),
        (30.586, 3.9, 1.80518),  # 5
        (65.175, d6, None),
        (61.327, 1.5, 1.84666),
        (25.956, 0.07, None),
        (27.135, 4.0, 1.6968),
        (-157.956, 0.1, None),  # 10
        (35.052, 3.15, 1.6968),
        (-166.755, d12, None),
        (0.0, 1.75, None),
        (-51.65, 2.1, 1.80518),
        (-25.09, 1.3, 1.60311),  # 15
        (46.084, d16, None),
        (122.517, 1.3, 1.80518),
        (31.966, 0.42, None),
        (35.15, 5.0, 1.58313),
        (-37.015, d20, None),  # 20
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
