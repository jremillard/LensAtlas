"""Zoom lens, 8 elements, 10 to 28 mm, f/3.44 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d14, d16
    1: (28.89812, 16.6914, 4.000002),
    2: (10.91266, 25.23855, 4.000023),
    3: (0.81878, 38.66977, 4.000104),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.9625, 2.2189e-05, 1.4059e-05, 0.0, -2.767e-07, 0.0, 1.8788e-09, 0.0, -2.5691e-11),
}  # fmt: skip


def rows(d5, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (105.0231, 1.2, 1.7725),  # 1
        (10.2544, 0.12, 1.55389),
        (7.615, 7.8765, None),
        (21.0175, 2.0, 1.86074),
        (41.449, d5, None),  # 5
        (24.2369, 2.2, 1.497),
        (-52.699, 3.027, None),
        (0.0, 1.2, None),
        (14.5431, 2.5, 1.5168),
        (-17.8265, 3.0769, 1.7725),  # 10
        (38.5194, 3.0769, None),
        (38.5194, 0.8, 1.834),
        (9.2561, 4.0, 1.5168),
        (-16.904, d14, None),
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
