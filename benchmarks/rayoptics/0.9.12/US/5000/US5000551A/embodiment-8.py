"""Zoom lens, 13 elements, 36.033 to 103.011 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.3272, 15.0199, 8.8935, 41.74261),
    2: (12.173, 8.9324, 7.5246, 51.58697),
    3: (22.8825, 2.9214, 7.1646, 60.07225),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.724e-06, -6.826e-08, 4.312e-10, -1.677e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (113.125, 1.5, 1.86074),  # 1
        (57.134, 7.3, 1.5186),
        (-126.031, 0.1, None),
        (33.04, 3.8, 1.6516),
        (54.293, d5, None),  # 5
        (52.18, 1.5, 1.67025),
        (12.713, 5.1, None),
        (-24.918, 1.1, 1.7481),
        (32.898, 2.3, 1.86074),
        (167.263, 0.1, None),  # 10
        (27.406, 1.9, 1.80458),
        (52.45, d12, None),
        (51.155, 3.5, 1.5186),
        (-38.045, 0.1, None),
        (20.881, 6.2, 1.50137),  # 15
        (-21.302, 3.0, 1.80384),
        (64.699, d17, None),
        (-7924.511, 4.5, 1.65844),
        (-23.176, 0.1, None),
        (78.513, 3.3, 1.6228),  # 20
        (-51.82, 2.4, None),
        (-19.489, 1.2, 1.79631),
        (-325.859, d23, None),  # 23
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
