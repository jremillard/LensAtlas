"""Viewfinder with real image. RayOptics 0.9.12.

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
    5: (0.0, -9.286e-07, 0.0),
    12: (0.0, -0.0001168, -1.464e-07),
    14: (-1.0, -4.6e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.933, 4.5, 1.51633),  # 1
    (-90.773, 8.0, None),
    (-50.707, 3.0, 1.60342),
    (49.852, 20.68, None),
    (71.184, 4.0, 1.5258),  # 5
    (-124.599, 19.5, None),
    (0.0, 34.0, 1.56883),
    (0.0, 2.0, None),
    (0.0, 32.0, 1.56883),
    (0.0, 5.0, None),  # 10
    (-10.527, 3.5, 1.49176),
    (-13.446, 12.73, None),
    (23.936, 6.77, 1.49176),
    (-10.075, 0.7, None),
    (-11.19, 2.0, 1.58547),  # 15
    (25.294, 0.2, None),
    (24.157, 6.2, 1.49176),
    (-15.26, 0.5, None),
    (22.703, 3.5, 1.60311),
    (-75.123, 15.0, None),  # 20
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
out["f0"] = focal_length(build(ROWS[0:6], first=1))
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["f2"] = focal_length(build(ROWS[2:4], first=3))
out["f3"] = focal_length(build(ROWS[4:6], first=5))
out["f12"] = focal_length(build(ROWS[0:4], first=1))
print(json.dumps(out))
