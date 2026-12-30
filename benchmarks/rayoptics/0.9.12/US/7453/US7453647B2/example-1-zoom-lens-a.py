"""Zoom lens, 7 elements, 5.85 to 16.65 mm, f/2.77 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (16.2664, 4.5682, 0.983287),
    2: (11.2138, 7.1568, 0.984797),
    3: (3.6659, 18.1686, 0.992454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-6.1687, -4.6911e-05, -1.8646e-06, 6.1417e-08, -6.2733e-10),
    15: (1.0692, 0.0010096, -8.0882e-06, 1.5737e-07, 6.9232e-09),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (71.9205, 1.95, 1.834),  # 1
        (10.8299, 2.0, None),
        (-83.3957, 0.9, 1.62041),
        (9.7238, 0.98, None),
        (10.972, 2.39, 1.75519),  # 5
        (70.2969, d6, None),
        (0.0, 0.4, None),
        (20.0828, 3.0, 1.60602),
        (-14.8754, 0.1, None),
        (5.8436, 2.5, 1.72),  # 10
        (-25.0045, 1.5, 1.75519),
        (3.892, 1.14, None),
        (0.0, d13, None),
        (100.0, 2.5, 1.58913),
        (-8.6501, 1.0, None),  # 15
        (0.0, 2.3, 1.54437),
        (0.0, 0.33, None),
        (0.0, 0.6, 1.51633),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
