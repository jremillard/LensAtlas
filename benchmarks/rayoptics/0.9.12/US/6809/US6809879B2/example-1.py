"""Zoom lens, 6 elements, 4.52153 to 12.8938 mm, f/2.6748 to 4.5245. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (13.11868, 2.53628, 1.4),
    2: (5.07598, 8.72101, 0.50385),
    3: (1.5, 13.15846, 0.9949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00064687, 7.9816e-06, -2.0304e-06),
    6: (0.0, -0.00095187, -4.3656e-06, -7.0479e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (79.4668, 0.7, 1.7432),  # 1
        (5.0248, 2.0, None),
        (7.7722, 1.8, 1.84666),
        (12.83, d4, None),
        (0.0, 1.2, None),  # 5
        (3.819, 2.0, 1.8061),
        (14.0, 0.7, 1.84666),
        (3.2333, 0.4, None),
        (13.6941, 1.3, 1.6935),
        (-13.6343, d10, None),  # 10
        (41.4339, 1.8, 1.48749),
        (-10.813, d12, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.75, 1.51633),
        (0.0, 1.2098, None),  # 17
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
