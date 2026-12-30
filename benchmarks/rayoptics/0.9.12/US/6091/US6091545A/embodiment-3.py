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
    1: (0.0, 9.285e-05, 0.0),
    3: (0.0, 0.0002106, 0.0),
    6: (0.0, 0.0005266, 1.53e-05),
    8: (0.0, 0.0003137, -1.093e-06),
    11: (0.0, -5.216e-05, 0.0),
    14: (0.0, 3.525e-05, -8.281e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-32.53, 1.5, 1.49176),  # 1
    (7.5, 8.33, None),
    (8.79, 2.8, 1.49176),
    (-8.63, 0.2, None),
    (-10.63, 1.5, 1.58547),  # 5
    (-28.44, 20.05, None),
    (11.27, 3.37, 1.49176),
    (-40.71, 9.23, None),
    (0.0, 21.7, 1.49176),
    (0.0, 0.2, None),  # 10
    (17.16, 2.5, 1.49176),
    (28.63, 9.0, None),
    (0.0, 2.6, 1.49176),
    (-17.92, 0.0, None),  # 14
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
out["f_eyepiece"] = focal_length(build(ROWS[10:14], first=11))
out["diopter"] = None  # this program cannot calculate it
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
