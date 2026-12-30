"""Zoom lens, 10 elements, 28.9 to 101.35 mm, f/3.9 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18, d20
    1: (3.19, 19.66, 7.33, 0.59, 38.351386),
    2: (13.49, 9.96, 3.57, 12.07, 38.342912),
    3: (35.16, 2.74, 0.58, 23.81, 38.337778),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-2.17667, 6.08145e-05, 2.914e-07, 7.21778e-10, -6.40744e-12),
    20: (-1408.41, 3.34051e-06, -1.14059e-08, 3.97146e-12, 3.81791e-14),
}  # fmt: skip


def rows(d3, d9, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (57.941, 7.43, 1.696797),  # 1
        (-166.114, 1.8, 1.84666),
        (436.908, d3, None),
        (183.345, 1.4, 1.743198),
        (14.866, 5.68, None),  # 5
        (-57.304, 1.1, 1.712995),
        (30.17, 0.12, None),
        (24.075, 3.39, 1.84666),
        (479.14, d9, None),
        (0.0, 0.4, None),  # 10
        (35.55, 2.42, 1.696797),
        (-58.869, 0.41, None),
        (-33.069, 1.0, 1.84666),
        (-243.194, d14, None),
        (18.423, 3.74, 1.48749),  # 15
        (-63.379, 9.49, None),
        (-29.726, 1.8, 1.58306),
        (-50.337, d18, None),
        (-259.166, 1.5, 1.49171),
        (428.319, d20, None),  # 20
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
