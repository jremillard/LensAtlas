"""Zoom lens, 13 elements, 36.033 to 103.013 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.7902, 14.2575, 9.1067, 41.41519),
    2: (12.636, 8.17, 7.7378, 51.26097),
    3: (23.3455, 2.159, 7.3778, 59.74878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -3.808e-06, -1.145e-07, 1.538e-09, -1.336e-11),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (118.343, 1.5, 1.86074),  # 1
        (58.652, 7.3, 1.5186),
        (-122.366, 0.1, None),
        (33.396, 3.8, 1.6968),
        (52.877, d5, None),  # 5
        (85.328, 1.5, 1.67025),
        (13.626, 5.1, None),
        (-24.265, 2.4, 1.80458),
        (-13.985, 1.2, 1.78797),
        (-1196.567, 0.2, None),  # 10
        (31.517, 2.3, 1.80458),
        (70.772, d12, None),
        (47.033, 3.5, 1.5168),
        (-38.87, 0.1, None),
        (20.876, 6.2, 1.50137),  # 15
        (-21.57, 3.0, 1.80384),
        (59.933, d17, None),
        (356.27, 4.5, 1.6172),
        (-22.902, 0.1, None),
        (78.513, 3.3, 1.6516),  # 20
        (-56.099, 2.4, None),
        (-19.489, 1.2, 1.79631),
        (-387.656, d23, None),  # 23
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
