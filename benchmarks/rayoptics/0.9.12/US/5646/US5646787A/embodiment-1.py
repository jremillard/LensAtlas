"""Zoom lens, 7 elements, 39.2 to 101.7 mm, f/4.66 to 8.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14
    1: (16.1121, 8.973136),
    2: (7.7172, 33.241238),
    3: (2.5, 72.45144),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.0539e-05, 1.3321e-07, -3.494e-09, 3.6384e-11, 0.0),
    10: (-5.1349, 4.2013e-05, 6.2825e-07, -7.7156e-09, 1.2551e-10, -5.864e-13),
    12: (0.0, 1.5851e-06, 4.8733e-07, -5.0359e-09, 5.52e-11, 4.0712e-14),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (15.6407, 2.3, 1.51633),  # 1
        (31.5907, 1.982, None),
        (-15.5977, 1.4, 1.79952),
        (66.4091, 0.913, None),
        (-130.1853, 3.576, 1.51633),  # 5
        (-13.7137, 0.15, None),
        (29.3015, 3.0, 1.56873),
        (-34.774, 0.8, None),
        (0.0, d9, None),
        (-100.0772, 1.5, 1.8044),  # 10
        (50.0317, 3.232, 1.60342),
        (-26.9662, 3.709, None),
        (-10.9183, 1.5, 1.6968),
        (-39.1314, d14, None),  # 14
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
