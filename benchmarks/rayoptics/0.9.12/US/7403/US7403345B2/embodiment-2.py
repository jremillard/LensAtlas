"""Zoom lens, 8 elements, 6.42 to 18.48952 mm, f/1.8778 to 3.4338. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d10, d14, d18
    1: (14.88305, 1.89485, 3.26126, 0.50009),
    2: (6.9758, 6.1955, 2.5341, 0.49998),
    3: (2.28964, 11.88154, 1.6, 0.49965),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-6.7681, 0.0, 1.0812e-06, -1.3937e-08),
    3: (-7.1823, 0.00025037, 4.0271e-07, -1.3487e-08),
    5: (-1.0055, -0.00021413, 0.0, 0.0),
    6: (-43.9099, -0.00012952, 0.0, 0.0),
    10: (0.0, -0.003691, 8.6183e-05, -2.7146e-05),
    11: (0.0, -0.00048312, 1.1957e-05, 0.0),
    13: (0.0, -0.00037266, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-12.3442, 0.8, 1.497),  # 1
        (13.4553, 0.5314, 1.63494),
        (28.523, d3, None),
        (0.0, 0.3, None),
        (9.0189, 1.7947, 1.77377),  # 5
        (-17.3973, 0.0791, None),
        (7.2281, 1.7188, 1.816),
        (-40.0282, 0.4, 1.76182),
        (5.8, 0.1, 1.63494),
        (3.3167, d10, None),  # 10
        (-17.7768, 0.5, 1.497),
        (390.0428, 2.38679, None),
        (75.0584, 1.35, 1.83481),
        (-9.4, d14, None),
        (0.0, 0.5, 1.54771),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
