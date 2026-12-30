"""Zoom lens, 11 elements, 38.7 to 151.2 mm, f/4.63 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (0.63, 4.91, 10.43, 9.25885),
    2: (4.29, 4.22, 6.83, 21.278107),
    3: (11.93, 5.94, 0.82, 74.967829),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -5.24418e-05, -6.15654e-07, -3.20819e-09),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-23.591, 0.9, 1.84666),  # 1
        (-34.005, 0.12, None),
        (35.795, 2.25, 1.48749),
        (-35.795, d4, None),
        (-27.682, 1.09, 1.772499),  # 5
        (191.36, 0.98, None),
        (4979.008, 1.5, 1.805181),
        (-29.388, 0.98, None),
        (0.0, d9, None),
        (-12.501, 0.9, 1.73077),  # 10
        (-25.736, 1.98, None),
        (-31.32, 2.23, 1.48749),
        (-11.033, 0.1, None),
        (27.124, 0.9, 1.84666),
        (16.9, 3.96, 1.51633),  # 15
        (-34.92, d16, None),
        (-44.517, 2.45, 1.84666),
        (-18.8, 0.1, None),
        (-24.521, 1.2, 1.772499),
        (90.405, 4.63, None),  # 20
        (-14.154, 1.35, 1.772499),
        (-52.584, d22, None),  # 22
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
