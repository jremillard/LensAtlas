"""Lens with several focus positions, 10 elements, 35 to 32.24 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10, d18
    1: (1e10, 8.398, 6.626, 57.99956),
    2: (310.3378, 10.983, 4.041, 57.99958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, -9.738e-07, -4.28e-09, -5.584e-12),
    18: (0.0, 5.442e-06, 4.855e-09, 7.14e-11),
}  # fmt: skip


def rows(d7, d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (47.53, 2.4, 1.7725),  # 1
        (24.551, 10.724, None),
        (163.125, 2.4, 1.804),
        (27.442, 0.2, 1.53256),
        (22.55, 13.368, None),  # 5
        (88.687, 3.488, 1.84666),
        (352.28, d7, None),
        (41.972, 12.623, 1.53202),
        (-50.488, 3.0, 1.8061),
        (-61.672, d10, None),  # 10
        (0.0, 1.7, None),
        (35.629, 5.722, 1.48749),
        (-36.978, 1.5, 1.80147),
        (1894.821, 12.172, None),
        (108.674, 3.0, 1.80518),  # 15
        (36.129, 1.08, None),
        (91.811, 3.599, 1.58636),
        (-45.628, d18, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
