"""Zoom lens, 10 elements, 8.2 to 80 mm, f/1.85 to 2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19, d21
    1: (1.0, 12.31, 7.891, 4.636, 6.641, 2.005314),
    2: (19.409, 4.8, 4.0, 5.4, 9.768, 2.004771),
    3: (31.267, 1.0, 2.0, 16.168, 1.0, 2.005923),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.1549e-05, -4.5707e-06, 2.3628e-07, -3.773e-09),
    12: (0.0, -0.00015559, -1.0489e-06, -1.5414e-09, -2.8881e-10),
    18: (0.0, -6.4665e-05, -3.2357e-06, 1.1063e-07, -1.2647e-09),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (59.14, 1.2, 1.84666),  # 1
        (33.7579, 4.2, 1.56873),
        (-5674.2766, 0.15, None),
        (32.7237, 3.4, 1.63854),
        (128.2877, d5, None),  # 5
        (85.8683, 1.0, 1.85026),
        (7.4123, 3.0, None),
        (-13.701, 1.0, 1.48749),
        (9.9296, 3.0, 1.80518),
        (-172.7422, d10, None),  # 10
        (0.0, d11, None),
        (8.9287, 4.1, 1.58913),
        (1175.1078, 0.15, None),
        (15.2025, 2.3, 1.48749),
        (93.2588, 0.15, None),  # 15
        (16.0586, 0.9, 1.84666),
        (6.5439, d17, None),
        (10.4064, 3.5, 1.48749),
        (-101.7286, d19, None),
        (0.0, 5.55, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
