"""Zoom lens, 4 elements, 36.2 to 101.51 mm, f/4.1 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d9
    1: (9.77, 17.76, 3.98, 6.42163),
    2: (9.61, 7.81, 4.16, 32.36802),
    3: (8.95, 2.97, 4.27, 67.32141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.83e-05, -2.41e-07, -3.14e-09, -1.78e-12),
    4: (0.0, 2.05e-05, -1.82e-08, 0.0, 0.0),
    7: (0.0, -3.1e-05, 7.72e-08, -1.73e-09, 4.32e-12),
}  # fmt: skip


def rows(d2, d5, d7, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (23.31, 1.5, 1.84666),  # 1
        (18.89, d2, None),
        (205.4, 3.0, 1.497),
        (-13.5, 1.0, None),
        (0.0, d5, None),  # 5
        (-52.87, 3.0, 1.59551),
        (-23.21, d7, None),
        (-14.43, 1.7, 1.7725),
        (45551.8, d9, None),  # 9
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
