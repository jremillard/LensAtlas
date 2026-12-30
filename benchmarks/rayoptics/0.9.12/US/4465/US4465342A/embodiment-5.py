"""Zoom lens, 15 elements, 14 to 42 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.7  # no value depends on it

POSITIONS = {  # d4, d10, d25
    1: (1.0818, 14.2166, 10.79353),
    2: (10.4206, 9.4556, 10.79346),
    3: (16.2018, 0.6137, 10.79337),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 6.5747e-06, -6.3596e-09),
    7: (0.0, -3.6487e-05, 4.1893e-09),
    14: (0.0, 0.00013701, 5.7667e-07),
}  # fmt: skip


def rows(d4, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (36.2, 7.5, 1.6516),  # 1
        (-38.448, 1.1, 1.84666),
        (-83.901, 0.21, 1.55),
        (-64.273, d4, None),
        (659.736, 0.9, 1.7725),  # 5
        (16.915, 0.15, 1.55),
        (14.351, 3.1, None),
        (-16.132, 0.9, 1.834),
        (15.609, 2.9, 1.84666),
        (-40.884, d10, None),  # 10
        (14.266, 6.3, 1.6779),
        (0.0, 0.7, 1.80518),
        (22.441, 0.1, 1.55),
        (35.996, 2.1, None),
        (0.0, 1.0, None),  # 15
        (19.344, 2.8, 1.7725),
        (192.696, 0.2, None),
        (12.46, 3.18, 1.7725),
        (92.413, 0.89, None),
        (26.314, 1.0, 1.80518),  # 20
        (6.311, 2.95, None),
        (37.932, 1.0, 1.834),
        (12.966, 0.47, None),
        (11.143, 2.28, 1.8061),
        (-86.387, d25, None),  # 25
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:4], first=1))
out["fg2"] = focal_length(build(table[4:10], first=5))
out["fg3"] = focal_length(build(table[10:25], first=11))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
