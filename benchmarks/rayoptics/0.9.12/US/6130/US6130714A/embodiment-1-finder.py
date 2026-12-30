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

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -0.00084555, 3.0826e-05, -3.5788e-07),
    25: (0.0, -0.00010715, -3.3418e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.0, 2.2, 1.78472),  # 1
    (-167.733, 0.1, None),
    (15.328, 1.0, 1.7725),
    (5.731, 3.89, None),
    (-6.787, 1.5, 1.6516),  # 5
    (-56.816, 11.55, None),
    (11.004, 1.3, 1.755),
    (-40.098, 0.1, None),
    (8.686, 1.4, 1.6968),
    (-15.529, 0.19, None),  # 10
    (-8.663, 0.8, 1.68893),
    (6.178, 1.17, None),
    (41.44, 1.5, 1.7725),
    (-7.889, 0.8, None),
    (0.0, 5.6, 1.51633),  # 15
    (0.0, 0.8, None),
    (-8.154, 1.0, 1.83481),
    (10.212, 3.19, None),
    (47.85, 4.0, 1.84666),
    (-10.239, 1.03, None),  # 20
    (0.0, 1.0, 1.51633),
    (0.0, 1.43, None),
    (0.0, 23.0, 1.49176),
    (0.0, 1.8, None),
    (13.683, 2.5, 1.49176),  # 25
    (-34.096, 1.8, None),
    (0.0, 1.5, 1.49176),
    (0.0, 12.0, None),  # 28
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
out["f_40"] = focal_length(build(ROWS[16:18], first=17))
out["f_C"] = focal_length(build(ROWS[18:20], first=19))
out["f_50"] = focal_length(build(ROWS[24:26], first=25))
print(json.dumps(out))
