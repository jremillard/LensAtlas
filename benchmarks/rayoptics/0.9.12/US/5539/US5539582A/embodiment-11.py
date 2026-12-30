"""Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d12, d16
    1: (13.051, 6.0, 11.679, 13.663296),
    2: (7.298, 6.0, 4.719, 37.893432),
    3: (2.9, 0.0, 3.15, 64.163589),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.0838e-05, 7.9022e-08, -1.0651e-08, 1.2956e-10, -1.247e-12),
    7: (0.0, 3.0397e-06, 7.9573e-08, -7.5313e-09, -6.4351e-12, 2.0373e-13),
    13: (0.0, 4.3636e-05, -5.6373e-08, 8.2388e-09, -9.5917e-11, 5.3571e-13),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (145.94, 1.63, 1.713),  # 1
        (15.098, 1.661, None),
        (16.458, 4.3, 1.6398),
        (44.779, d4, None),
        (0.0, d5, None),  # 5
        (14.168, 4.773, 1.60311),
        (-839.292, 0.578, None),
        (-218.384, 4.183, 1.84666),
        (14.847, 0.5, None),
        (21.438, 3.633, 1.6398),  # 10
        (-23.38, 1.69, None),
        (0.0, d12, None),
        (-69.203, 3.65, 1.5834),
        (-17.995, 2.45, None),
        (-11.66, 1.5, 1.713),  # 15
        (-204.946, d16, None),  # 16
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
