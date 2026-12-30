"""Zoom lens, 7 elements, 6.31 to 10.56 mm, f/3.55 to 4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (8.34, 5.0, 0.530116),
    2: (2.94, 6.85, 0.526121),
    3: (1.0, 7.95, 0.53318),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.0664966, 0.000174069, 0.000467119, -0.000147826, 2.16085e-05),
    10: (4.27738, 0.00259427, 0.000136497, -1.57732e-05, 1.27714e-05),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (13.345, 1.0, 1.6968),  # 1
        (8.327, 3.41, None),
        (0.0, 12.0, 1.7725),
        (0.0, 0.72, None),
        (-13.225, 1.5, 1.84666),  # 5
        (-11.139, 0.7, 1.48749),
        (225.227, d7, None),
        (0.0, 0.3, None),
        (4.545, 2.2, 1.7432),
        (-12.519, 0.3, None),  # 10
        (-10.045, 1.0, 1.69895),
        (4.176, 0.2, None),
        (7.146, 2.0, 1.6968),
        (131.113, d14, None),
        (11.679, 1.5, 1.48749),  # 15
        (27.893, 1.0, None),
        (0.0, 1.25, 1.51633),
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
