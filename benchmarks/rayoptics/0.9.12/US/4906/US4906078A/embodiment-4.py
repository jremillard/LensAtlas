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
    1: (21.922, 13.211, 12.356),
    2: (15.395, 31.439, 0.656),
    3: (4.992, 39.497, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00011634, 0.0, 0.0, 0.0),
    10: (0.0, -1.7234e-05, 3.0064e-06, -6.4352e-08, 9.0312e-10),
    13: (0.0, -4.4249e-05, -3.6906e-07, -6.5538e-09, 0.0),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-69.42, 1.56, 1.49216),  # 1
        (15.693, d2, None),
        (22.782, 2.0, 1.72916),
        (-35.678, 1.21, None),
        (-11.979, 1.34, 1.80518),  # 5
        (-50.276, 1.0, None),
        (-434.06, 2.9, 1.49216),
        (-9.795, d8, None),
        (-108.802, 2.5, 1.49216),
        (-21.628, d10, None),  # 10
        (22.627, 43.4, 1.49216),
        (-22.627, 0.2, None),
        (9.977, 2.76, 1.49216),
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
