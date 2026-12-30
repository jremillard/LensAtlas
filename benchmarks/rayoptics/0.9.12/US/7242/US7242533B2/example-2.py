"""Zoom lens, 7 elements, 17.85 to 44.18 mm, f/3.56 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.89  # no value depends on it

POSITIONS = {  # d6, d15
    1: (39.26, 29.98),
    2: (19.74, 39.03),
    3: (3.9, 57.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.06, 5.62956e-05, -1.74033e-07, 2.70187e-10),
    4: (-0.433, 4.68598e-05, -1.94817e-07, -4.61179e-10),
    15: (-0.325, 5.46162e-05, 1.70528e-07, 3.21557e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (76.207, 1.8, 1.58913),  # 1
        (14.792, 4.95, None),
        (53.628, 2.4, 1.52542),
        (18.49, 5.21, None),
        (22.802, 3.75, 1.6727),  # 5
        (49.181, d6, None),
        (0.0, 1.0, None),
        (22.294, 4.03, 1.65844),
        (-481.314, 5.22, None),
        (-34.674, 2.25, 1.76182),  # 10
        (73.003, 0.5, None),
        (23.85, 3.94, 1.48749),
        (-41.25, 4.61, None),
        (-66.092, 2.5, 1.52542),
        (-52.926, d15, None),  # 15
        (0.0, 0.62, 1.51633),
        (0.0, 1.21, None),
        (0.0, 0.45, 1.542),
        (0.0, 2.8, 1.54424),
        (0.0, 0.15, None),  # 20
        (0.0, 0.76, 1.5231),
        (0.0, 1.06, None),  # 22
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
