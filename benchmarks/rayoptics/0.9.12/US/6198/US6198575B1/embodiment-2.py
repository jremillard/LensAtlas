"""Telescope with image stabilizing, 8 elements, about 7.9×. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.8e-07, 6e-11, 0.0),
    10: (0.0, -4.49e-06, -6.07e-08, -1.05e-08),
    13: (-1.0, -4.6e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (107.873, 3.5, 1.5258),  # 1
    (-184.595, 40.36, None),
    (19.149, 6.0, 1.51633),
    (-69.05, 3.55, 1.62004),
    (17.7, 11.07, None),  # 5
    (0.0, 34.0, 1.56883),
    (0.0, 2.0, None),
    (0.0, 32.0, 1.56883),
    (0.0, 5.54, None),
    (8.643, 4.0, 1.58547),  # 10
    (7.471, 12.25, None),
    (23.936, 6.77, 1.49176),
    (-10.075, 0.7, None),
    (-11.19, 2.0, 1.58547),
    (25.294, 0.2, None),  # 15
    (24.157, 6.2, 1.49176),
    (-15.26, 0.5, None),
    (22.703, 3.5, 1.60311),
    (-75.123, 0.0, None),  # 19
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
out["f_objective"] = focal_length(build(ROWS[0:5], first=1))
out["vergence"] = None  # this program cannot calculate it
print(json.dumps(out))
