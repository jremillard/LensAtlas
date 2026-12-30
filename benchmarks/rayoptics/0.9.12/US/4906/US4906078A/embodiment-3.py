"""Zoom viewfinder, angular magnification 0.45 to 1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d9
    1: (25.92, 0.5, 14.89),
    2: (13.19, 15.76, 12.36),
    3: (1.6, 29.0, 10.71),
}

ASPHERES = {  # surface: K, A6, A8, A10
    6: (0.0, -1.12e-09, -6.44e-07, 3.7e-09),
    9: (0.0, 5.48e-05, -1.87e-07, -8.1e-10),
}  # fmt: skip


def rows(d2, d7, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (1160.75, 1.2, 1.49216),  # 1
        (23.21, d2, None),
        (23.38, 3.5, 1.60311),
        (-18.0, 1.0, 1.6727),
        (28.934, 0.5, None),  # 5
        (29.4, 3.0, 1.49216),
        (-20.179, d7, None),
        (27.49, 3.0, 1.49216),
        (-27.967, d9, None),
        (0.0, 33.0, 1.51633),  # 10
        (0.0, 0.5, None),
        (0.0, 2.6, 1.49216),
        (-22.96, 0.5, None),
        (30.03, 2.8, 1.51633),
        (-15.87, 1.2, 1.60342),  # 15
        (-77.9, 15.0, None),
        (0.0, 0.0, None),  # 17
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
out["fii"] = focal_length(build(table[5:7], first=6))
out["fi_1"] = focal_length(build(table[0:9], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:9], first=1))
print(json.dumps(out))
