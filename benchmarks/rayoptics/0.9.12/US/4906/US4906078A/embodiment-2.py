"""Zoom viewfinder of a camera. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (34.185, 1.0, 15.651),
    2: (19.304, 18.512, 13.02),
    3: (5.465, 33.87, 11.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -4.1861e-05, 2.6746e-07, -5.933e-09),
    10: (0.0, 2.1247e-05, -1.0853e-08, -2.7821e-10),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (76.447, 1.56, 1.49216),  # 1
        (18.75, d2, None),
        (18.46, 3.7, 1.51633),
        (-26.042, 1.0, None),
        (-17.15, 1.34, 1.72342),  # 5
        (46.405, 1.0, None),
        (71.4328, 3.5, 1.49216),
        (-14.034, d8, None),
        (18.569, 3.1, 1.49216),
        (-90.8889, d10, None),  # 10
        (0.0, 1.0, 1.49216),
        (0.0, 0.5, None),
        (0.0, 37.0, 1.49216),
        (0.0, 0.7, None),
        (37.703, 4.5, 1.69895),  # 15
        (-27.78, 0.5, None),
        (16.304, 5.8, 1.51633),
        (-19.11, 1.3, 1.80518),
        (26.517, 15.0, None),
        (0.0, 0.0, None),  # 20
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
out["fii"] = focal_length(build(table[10:19], first=11))
out["fi_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:10], first=1))
print(json.dumps(out))
