"""Wide projection lens with room for a folding mirror, 9.928 mm F/2.39, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 9
EPD = 0.5  # no value depends on it
DISTANCE = 718.391  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.3528e-07, 4.7642e-10, -4.1052e-13, 1.098e-17, 9.3193e-20, -9.4722e-24),
    2: (-0.6, -4.4618e-06, -1.7205e-08, 2.2879e-11, -2.134e-14, -7.7601e-17, 5.6963e-20),
    3: (-112.6, -1.8536e-05, 3.4871e-09, 1.6303e-11, 9.0823e-15, -1.9046e-17, -3.3423e-21),
    4: (-0.4, -1.4416e-05, 2.2218e-08, -2.0216e-12, -1.12e-14, 2.433e-16, -4.1398e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (195.6475, 5.0, 1.49378),  # 1
    (17.4828, 25.58, None),
    (-1053.437, 6.0, 1.49378),
    (27.742, 35.79, None),
    (186.96, 16.04, 1.70557),  # 5
    (-34.217, 3.1, 1.7231),
    (-60.335, 31.48, None),
    (0.0, 24.0, None),
    (0.0, 5.84, None),
    (-133.9, 3.0, 1.51825),  # 10
    (-77.68, 15.92, None),
    (-220.075, 7.6, 1.4572),
    (-17.828, 1.56, 1.80811),
    (-43.893, 2.44, None),
    (47.77, 7.7, 1.6052),  # 15
    (-56.183, 0.25, None),
    (67.48, 1.83, 1.79012),
    (18.83, 12.0, 1.49845),
    (-57.135, 4.0, None),
    (0.0, 25.0, 1.51825),  # 20
    (0.0, 3.0, None),
    (0.0, 3.0, 1.46618),
    (0.0, 0.48073, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[4:6], first=5))
out["element_4"] = 1 / focal_length(build(ROWS[5:7], front=1.70557, first=6))
out["element_5"] = 1 / focal_length(build(ROWS[9:11], first=10))
out["element_6"] = 1 / focal_length(build(ROWS[11:13], first=12))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], front=1.4572, first=13))
out["element_8"] = 1 / focal_length(build(ROWS[14:16], first=15))
out["element_9"] = 1 / focal_length(build(ROWS[16:18], first=17))
out["element_10"] = 1 / focal_length(build(ROWS[17:19], front=1.79012, first=18))
print(json.dumps(out))
