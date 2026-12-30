"""Zoom lens, 5 elements, 39.2 to 106.9 mm, f/3.7 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (17.49, 8.158994),
    2: (9.3, 32.145063),
    3: (4.3, 72.082639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.91122, -5.6656e-05, -9.7061e-07, -4.6257e-09, 0.0, 0.0),
    4: (0.30361, 1.1365e-05, -7.0899e-07, -2.1974e-10, 0.0, 0.0),
    7: (-0.93396, 5.1969e-05, 1.3581e-07, 1.6289e-09, -2.2552e-11, 1.8609e-13),
    8: (0.00035115, -2.7714e-07, -2.8e-08, -4.8353e-10, -4.9531e-12, -3.5276e-14),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.84666),  # 1
        (79.248, 1.2, None),
        (21.137, 2.0, 1.583),
        (20.401, 5.16, None),
        (77.795, 6.0, 1.51633),  # 5
        (-14.407, d6, None),
        (-35.549, 3.4, 1.497),
        (-23.052, 4.95, None),
        (-11.141, 1.5, 1.713),
        (-38.735, d10, None),  # 10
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
