"""Zoom lens, 6 elements, 32.5 to 65 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (8.61, 9.480008),
    2: (3.94, 23.820043),
    3: (1.11, 41.231233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001525, 7.046e-07, 2.937e-08, 0.0),
    10: (0.0, -4.656e-05, -1.927e-08, -4.801e-09, 8.458e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (13.45, 1.5, 1.548141),  # 1
        (15.81, 0.67, None),
        (-236.05, 1.06, 1.658296),
        (95.24, 3.48, None),
        (75.34, 1.12, 1.846659),  # 5
        (21.5, 0.94, None),
        (24.95, 4.42, 1.622799),
        (-12.65, d8, None),
        (-33.58, 2.5, 1.68893),
        (-21.9, 4.87, None),  # 10
        (-10.29, 1.44, 1.693501),
        (-91.75, d12, None),  # 12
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
