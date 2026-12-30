"""Zoom lens, 8 elements, 5.5 to 16.5 mm, f/2.55 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (14.16, 5.0, 1.0, 1.486673),
    2: (5.41, 5.82, 8.36, 1.479921),
    3: (1.41, 1.2, 18.44, 1.476706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00021059, -1.67585e-06, 4.93547e-08, -4.92258e-10),
    10: (0.0, -0.000582318, -1.82948e-05, 5.23222e-07, -1.10775e-07),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (29.871, 0.8, 1.7433),  # 1
        (7.483, 1.57, None),
        (33.658, 0.8, 1.804),
        (8.073, 2.14, None),
        (11.586, 1.61, 1.846659),  # 5
        (35.803, d6, None),
        (7.04, 2.08, 1.696797),
        (55.063, 1.2, None),
        (0.0, 0.5, None),
        (8.72, 1.47, 1.7433),  # 10
        (38.584, 0.7, 1.84666),
        (5.563, d12, None),
        (14.954, 1.57, 1.48749),
        (-70.426, d14, None),
        (10.861, 2.3, 1.563839),  # 15
        (49.455, 2.0, None),
        (0.0, 2.61, 1.51633),
        (0.0, d18, None),  # 18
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
