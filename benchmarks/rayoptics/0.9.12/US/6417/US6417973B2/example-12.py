"""Zoom lens, 8 elements, 5.1 to 14.7 mm, f/2.563 to 4.555. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d8, d14, d16, d20
    1: (13.85112, 1.8857, 1.78523, 0.95966),
    2: (6.66139, 6.75477, 1.24854, 0.959669),
    3: (2.0, 13.41891, 1.12626, 0.958164),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0003898, -1.1989e-05, -2.0218e-06),
    14: (0.0, 0.0018641, 6.5713e-05, -1.7732e-08),
}  # fmt: skip


def rows(d8, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (28.2152, 2.1, 1.834),  # 1
        (157.3993, 0.2, None),
        (34.3744, 0.7, 1.7859),
        (6.0, 2.6, None),
        (0.0, 0.7, 1.7725),  # 5
        (20.7013, 0.2, None),
        (8.1749, 1.78, 1.84666),
        (13.6341, d8, None),
        (0.0, 0.8, None),
        (4.3541, 2.75, 1.8061),  # 10
        (-50.0, 0.7, 1.78472),
        (3.2481, 0.955, None),
        (4.5965, 1.7, 1.6935),
        (12.3613, d14, None),
        (30.1243, 2.1, 1.72916),  # 15
        (-17.4688, d16, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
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
