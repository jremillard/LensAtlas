"""Viewfinder with a mirrored-in frame. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.0001649, 0.0),
    3: (0.0, 0.0001977, 0.0),
    6: (0.0, 0.0005282, 1.106e-05),
    8: (0.0, 0.0003089, -9.56e-07),
    11: (0.0, -4.724e-05, 0.0),
    16: (0.0, 7.604e-06, 1.245e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.13, 1.5, 1.49176),  # 1
    (8.5, 8.11, None),
    (8.56, 2.8, 1.49176),
    (-9.5, 0.2, None),
    (-10.6, 1.5, 1.58547),  # 5
    (-24.35, 21.33, None),
    (11.11, 3.33, 1.49176),
    (-48.32, 9.23, None),
    (0.0, 21.7, 1.49176),
    (0.0, 0.2, None),  # 10
    (20.39, 2.5, 1.49176),
    (30.03, 9.0, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.5, None),
    (55.14, 2.6, 1.49176),  # 15
    (-24.4, 0.0, None),  # 16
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
out["f_eyepiece"] = focal_length(build(ROWS[10:16], first=11))
out["diopter"] = None  # this program cannot calculate it
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
