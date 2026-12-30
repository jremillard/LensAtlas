"""Microscope objective for a close object, 10 elements, 9.35 mm, magnification 1.03, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.47  # no value depends on it
DISTANCE = 24.9935  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 9.03821e-05, 0.0),
    15: (0.0, -0.000116458, 0.0),
    16: (0.0, 0.000305202, 0.0),
    17: (0.0, 0.000425245, 0.0),
    18: (0.0, -0.000851966, -6.89946e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 3.29, 1.497),  # 1
    (-27.197, 0.4, None),
    (12.782, 3.47, 1.497),
    (186.607, 0.99, None),
    (10.29, 3.5, 1.618),  # 5
    (-17.388, 0.86, 1.72047),
    (6.09, 1.02, None),
    (0.0, 0.75, None),
    (-12.294, 0.7, 1.90366),
    (-69.652, 1.69, 1.618),  # 10
    (-20.0, 0.1, None),
    (8.145, 3.21, 1.497),
    (-15.0, 0.95, 1.51742),
    (11.934, 0.72, None),
    (12.723, 2.63, 1.58364),  # 15
    (-12.612, 5.7, None),
    (-5.132, 0.73, 1.53368),
    (-59.83, 3.7, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.31, None),  # 20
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
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
print(json.dumps(out))
