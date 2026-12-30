"""Telecentric projector lens with prism, 14 mm F/3, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -8.6804e-06, -3.2983e-08, 1.2539e-11),
    5: (0.0, -9.0326e-06, 4.2587e-08, -7.534e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (179.586, 3.5, 1.48749),  # 1
    (22.101, 8.0, None),
    (31.041, 4.5, 1.4914),
    (17.683, 41.7, None),
    (25.501, 2.5, 1.80518),  # 5
    (75.273, 0.5, None),
    (0.0, 15.0, None),
    (-114.056, 2.2, 1.7552),
    (19.23, 8.0, 1.618),
    (-34.146, 0.3, None),  # 10
    (76.958, 2.0, 1.65412),
    (26.263, 4.3, None),
    (189.654, 5.7, 1.497),
    (-42.453, 0.3, None),
    (28.027, 9.0, 1.497),  # 15
    (-119.185, 5.0, None),
    (0.0, 27.0, 1.5168),
    (0.0, 1.395187, None),  # 18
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_12"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
