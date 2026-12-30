"""Zoom lens, 17 elements, 28.8 to 77.63 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d19, d29
    1: (44.57, 1.29, 10.32, 50.80695),
    2: (13.71, 11.29, 5.88, 55.61919),
    3: (1.67, 21.29, 1.44, 60.42137),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 7.15543e-07, -2.45904e-10, -1.41751e-13),
    8: (0.0, -3.12771e-07, 9.59892e-11, 0.0),
}  # fmt: skip


def rows(d7, d13, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (107.701, 2.2, 1.83481),  # 1
        (43.329, 16.0, None),
        (-663.644, 2.0, 1.83481),
        (35.965, 5.0, 1.84666),
        (96.556, 1.5, None),  # 5
        (56.255, 2.5, 1.84666),
        (62.609, d7, None),
        (78.988, 1.5, 1.84666),
        (39.104, 7.5, 1.713),
        (-85.722, 0.1, None),  # 10
        (41.699, 7.0, 1.7725),
        (-136.277, 1.5, 1.84666),
        (183.298, d13, None),
        (0.0, 1.0, None),
        (413.138, 4.1, 1.84666),  # 15
        (-27.684, 1.1, 1.7725),
        (53.17, 2.8, None),
        (-32.983, 1.1, 1.83481),
        (-4847.456, d19, None),
        (-80.792, 1.2, 1.84666),  # 20
        (-461.613, 3.5, 1.713),
        (-36.396, 0.1, None),
        (45.586, 1.8, 1.76182),
        (37.053, 3.5, None),
        (-159.162, 2.5, 1.6968),  # 25
        (-56.467, 0.1, None),
        (95.167, 5.0, 1.713),
        (-47.606, 1.4, 1.84666),
        (-121.554, d29, None),  # 29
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
