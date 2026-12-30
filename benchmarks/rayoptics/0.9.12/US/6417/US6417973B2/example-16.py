"""Zoom lens, 7 elements, 4.503 to 12.9 mm, f/2.409 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14, d19
    1: (13.28426, 2.53628, 0.92173, 1.208916),
    2: (3.9656, 7.0977, 1.54147, 1.208198),
    3: (1.5, 13.37693, 0.98679, 1.207794),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00026043, 1.748e-05, -8.2296e-07),
    8: (0.0, 0.00046735, 5.7258e-06, 3.2901e-06),
    12: (0.0, 0.0037339, -3.6398e-05, 4.5323e-05),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (10.6805, 0.7, 1.8061),  # 1
        (5.3858, 2.0, None),
        (53.1437, 0.7, 1.7725),
        (9.7714, 0.6, None),
        (7.5402, 1.8, 1.84666),  # 5
        (14.1942, d6, None),
        (0.0, 1.2, None),
        (4.9282, 2.5, 1.8061),
        (-97.2877, 0.2, None),
        (-10.3515, 0.7, 1.84666),  # 10
        (9.5288, 2.0, 1.6935),
        (486.8769, d12, None),
        (19.373, 1.8, 1.60311),
        (-15.6402, d14, None),
        (0.0, 0.8, 1.51633),  # 15
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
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
