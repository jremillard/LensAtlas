"""Infrared zoom lens, 5 elements, 14.045 to 39.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d8, d10, d12
    1: (11.004, 29.092, 16.377, 1.5504, 17.993),
    2: (25.738, 14.358, 16.265, 1.662, 17.993),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-24.2387, 6.75847e-07, -1.45178e-10),
    3: (52.3315, -1.5132e-05, 1.85392e-07),
    4: (22.4166, -3.63164e-05, 1.44214e-07),
    10: (100.0693, 2.03354e-06, -1.72085e-08),
}  # fmt: skip


def rows(d2, d4, d8, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (168.1718, d2, None),
        (-120.5946, 2.0, 4.0032),
        (61.0847, d4, None),
        (33.6303, 1.5, 4.0032),  # 5
        (74.7907, 1.1002, None),
        (-142.3941, 1.5, 4.0032),
        (485.658, d8, None),
        (49.0, 3.0, 4.0032),
        (151.2012, d10, None),  # 10
        (0.0, 1.0, 4.0032),
        (0.0, d12, None),  # 12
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
