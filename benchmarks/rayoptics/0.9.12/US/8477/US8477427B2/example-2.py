"""Zoom lens, 8 elements, 10 to 27 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d14, d16
    1: (28.80009, 19.72964, 0.999946),
    2: (14.29588, 25.82014, 0.99991),
    3: (1.40325, 40.43735, 0.999777),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.9625, 2.2189e-05, 1.4059e-05, 0.0, -2.767e-07, 0.0, 1.8788e-09, 0.0, -2.5691e-11),
}  # fmt: skip


def rows(d5, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (110.3844, 1.2, 1.7725),  # 1
        (10.6, 0.12, 1.55389),
        (7.778, 8.4137, None),
        (21.8009, 2.0, 1.86074),
        (41.449, d5, None),  # 5
        (21.7685, 2.2, 1.497),
        (-77.462, 2.4786, None),
        (0.0, 1.2, None),
        (14.5431, 4.0, 1.5168),
        (-16.1757, 3.1, 1.7725),  # 10
        (28.0, 2.0, None),
        (28.0, 0.8, 1.834),
        (8.9802, 4.0, 1.5168),
        (-16.4808, d14, None),
        (0.0, 3.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
