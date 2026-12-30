"""Zoom lens, 5 elements, 39 to 82.51 mm, f/4.4 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (9.12, 14.90302),
    2: (3.21, 37.15746),
    3: (0.22, 60.9878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.5413, 3.021e-06, 2.61e-06, 1.113e-08, 2.785e-10, 4.123e-13, -1.187e-13),
    2: (-0.2056, 8.277e-05, 3.343e-06, 2.637e-08, 8.159e-11, -1.545e-12, 1.204e-13),
    6: (-0.9713, -3.134e-05, -3.891e-07, 1.916e-10, -1.182e-11, -2.309e-13, -2.179e-15),
    9: (-0.7335, -8.205e-06, -2.467e-07, 2.442e-09, 3.581e-12, -7.838e-13, 6.153e-15),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-27.61, 1.17, 1.5387),  # 1
        (-50.62, 0.2, None),
        (0.0, 5.32, None),
        (32.83, 1.5, 1.5949),
        (11.05, 6.3, 1.4938),  # 5
        (-13.23, d6, None),
        (-27.39, 2.5, 1.5949),
        (-15.9, 4.56, None),
        (-9.67, 2.0, 1.4938),
        (82.07, d10, None),  # 10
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
