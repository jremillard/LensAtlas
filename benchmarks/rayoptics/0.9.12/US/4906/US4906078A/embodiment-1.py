"""Zoom viewfinder, angular magnification 0.46 to 1.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (24.353, 6.156, 16.881),
    2: (13.981, 23.118, 10.291),
    3: (5.753, 38.638, 2.999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 9.9485e-05, -2.7888e-07, 9.1165e-09, 0.0),
    10: (0.0, 3.0403e-05, 8.3713e-07, -4.7674e-08, 7.8973e-10),
    13: (0.0, -4.4249e-05, -3.6906e-07, -6.5538e-09, 0.0),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-193.9146, 1.5593, 1.49216),  # 1
        (19.5937, d2, None),
        (26.9942, 2.0006, 1.72916),
        (-70.3255, 1.2097, None),
        (-13.2007, 1.3403, 1.80518),  # 5
        (-56.3597, 1.0002, None),
        (60.6809, 3.0002, 1.49216),
        (-11.1119, d8, None),
        (188.4302, 2.4997, 1.49216),
        (-27.1673, d10, None),  # 10
        (22.627, 43.4, 1.49216),
        (-22.627, 0.2, None),
        (9.9775, 2.76, 1.49216),
        (12.332, 16.3, None),
        (0.0, 0.0, None),  # 15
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
out["fii"] = focal_length(build(table[10:14], first=11))
out["fi_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:10], first=1))
print(json.dumps(out))
