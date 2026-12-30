"""Zoom lens, 7 elements, 8 to 24 mm, f/2.7 to 5.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (17.01, 4.02, 5.47, 0.004797),
    2: (7.85, 10.94, 4.42, -0.006271),
    3: (1.87, 22.08, 2.72, -0.00361),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00030077, -2.6537e-06, 0.0),
    9: (0.0, 0.00023133, 0.0, 0.0),
    13: (0.0, 0.0002251, -3.4352e-06, 2.0734e-09),
    14: (0.0, 0.0003, -5.1e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (24.776, 0.9, 1.883),  # 1
        (8.95, 2.24, None),
        (-51.45, 0.9, 1.834),
        (27.528, 0.84, None),
        (15.465, 2.0, 1.84666),  # 5
        (213.349, d6, None),
        (0.0, 1.0, None),
        (7.607, 2.82, 1.58913),
        (-23.232, 0.2, None),
        (17.477, 2.6, 1.804),  # 10
        (-9.499, 1.02, 1.6727),
        (4.856, d12, None),
        (68.003, 2.63, 1.58913),
        (-19.347, d14, None),
        (0.0, 2.7, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
