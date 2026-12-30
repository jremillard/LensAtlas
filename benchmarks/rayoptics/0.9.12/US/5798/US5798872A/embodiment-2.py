"""Zoom lens, 9 elements, 4.8 to 19.2 mm, f/2.8 to 4.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d11, d17
    1: (1.21911, 12.78374, 9.63508, 1.0),
    2: (8.77823, 5.22462, 6.89535, 3.73973),
    3: (12.00073, 2.00212, 1.5, 9.13508),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.0003398, -1.852e-05, -1.7438e-08),
    12: (0.0, -0.00024947, 3.4277e-08, -7.8226e-08),
}  # fmt: skip


def rows(d2, d7, d11, d17):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (20.6636, 4.8, 1.48749),  # 1
        (-533.1705, d2, None),
        (31.7012, 1.0, 1.7725),
        (4.7345, 4.2362, None),
        (23.3134, 1.0, 1.48749),  # 5
        (18.3749, 2.8, 1.72825),
        (22.8073, d7, None),
        (0.0, 1.0, None),
        (8.6138, 1.0, 1.6968),
        (4.4182, 2.5, 1.56138),  # 10
        (12.2819, d11, None),
        (7.5867, 2.9721, 1.713),
        (-232.4255, 0.15, None),
        (27.2266, 0.9866, 1.84666),
        (7.0388, 1.6607, None),  # 15
        (20.388, 2.2, 1.7725),
        (-20.2739, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),  # 20
        (0.0, 4.22, 1.617),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.9798, None),  # 24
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
