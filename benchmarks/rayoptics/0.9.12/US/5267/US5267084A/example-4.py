"""Zoom lens, 11 elements, 28.95 to 68.19 mm, f/3.6 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (3.0, 15.249, 6.64),
    2: (14.614, 7.588, 21.74),
    3: (24.952, 1.614, 42.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.2122e-05, 7.3888e-08, 4.4143e-10, 2.0132e-12),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-800.0, 2.3, 1.834),  # 1
        (32.873, 2.164, None),
        (36.376, 5.327, 1.51633),
        (7892.397, 0.2, None),
        (46.254, 5.68, 1.6223),  # 5
        (-97.767, d6, None),
        (-76.115, 1.3, 1.72916),
        (14.973, 3.315, None),
        (22.917, 3.6, 1.76182),
        (-58.481, 3.0, None),  # 10
        (0.0, 6.608, None),
        (-26.43, 1.214, 1.78472),
        (22.375, 5.341, 1.58913),
        (-23.179, 0.2, None),
        (69.729, 6.291, 1.56873),  # 15
        (-19.592, d16, None),
        (-46.811, 3.5, 1.80518),
        (-27.29, 0.2, None),
        (-83.026, 1.88, 1.7725),
        (334.95, 6.427, None),  # 20
        (-19.299, 2.1, 1.72916),
        (-112.63, d22, None),  # 22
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
