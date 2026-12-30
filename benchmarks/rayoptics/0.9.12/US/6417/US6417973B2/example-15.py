"""Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.608 to 4.489. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20
    1: (15.0839, 2.53628, 0.92173, 1.210013),
    2: (4.40851, 6.90868, 1.55996, 1.210048),
    3: (1.5, 13.07068, 0.99972, 1.209992),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00036019, -2.9205e-06, -1.7745e-07),
    8: (0.0, -6.797e-05, 3.2948e-06, -8.4365e-07),
    13: (0.0, 0.0016571, 5.7013e-05, 1.8429e-06),
}  # fmt: skip


def rows(d6, d13, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.3386, 0.7, 1.8061),  # 1
        (7.9569, 0.5, None),
        (12.9234, 0.7, 1.8061),
        (5.6199, 1.3, None),
        (7.6443, 1.8, 1.84666),  # 5
        (20.9906, d6, None),
        (0.0, 1.2, None),
        (6.12, 2.5, 1.8061),
        (-12.0, 0.7, 1.80518),
        (10.6145, 0.5, None),  # 10
        (12.5527, 0.7, 1.801),
        (5.4, 2.0, 1.6935),
        (26.5712, d13, None),
        (13.748, 1.8, 1.60311),
        (-31.8437, d15, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, d20, None),  # 20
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
