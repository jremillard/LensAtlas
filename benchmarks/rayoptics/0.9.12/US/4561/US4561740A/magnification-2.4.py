"""Speaker desk projector, 2.4 times, with the two extra lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3.331  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.90131, 1.41e-10, 4.27e-15),
    3: (0.88711, -5.18e-10, -1.01e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.03, 1.4913),  # 1
    (-205.4232, 17.46, None),
    (178.2214, 2.03, 1.4913),
    (0.0, 432.4, None),
    (62.941, 8.0, 1.5168),  # 5
    (127.001, 38.5, None),
    (112.047, 12.55, 1.5225),
    (-112.047, 7.1, None),
    (-59.44, 3.65, 1.5814),
    (221.433, 6.818, None),  # 10
    (-99.45, 11.12, 1.5311),
    (-50.9, 6.55, None),
    (-71.25, 3.0, 1.5168),
    (-234.048, 761.521, None),  # 14
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
radius, thickness, index = ROWS[4]
out["f_3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
