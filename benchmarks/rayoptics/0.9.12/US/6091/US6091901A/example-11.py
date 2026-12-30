"""Zoom lens, 8 elements, 31.31 to 147.46 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 2.64, 16.28, 5.993577),
    2: (31.02, 16.43, 2.49, 65.19074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (425.74, -0.00016791, -2.1453e-06, 3.9244e-08, -2.129e-09),
    14: (0.0, 1.6394e-05, -7.0685e-08, -1.7003e-10, -6.6592e-11),
    15: (-0.64311, 3.5297e-05, 4.1903e-08, 9.7848e-10, -1.2938e-11),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (391.436, 1.2, 1.77122),  # 1
        (30.31, 0.58, None),
        (31.878, 2.69, 1.60945),
        (-92.398, d4, None),
        (-73.239, 1.0, 1.8664),  # 5
        (34.478, 1.92, 1.847),
        (-2091.672, 0.2, None),
        (18.191, 1.98, 1.75212),
        (71.771, 0.69, None),
        (0.0, d10, None),  # 10
        (-168.167, 1.0, 1.8205),
        (20.635, 0.95, None),
        (34.845, 7.76, 1.49083),
        (-9.413, d14, None),
        (-11.047, 1.75, 1.70604),  # 15
        (-92.391, d16, None),  # 16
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
print(json.dumps(out))
