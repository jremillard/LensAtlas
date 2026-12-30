"""Wide projection lens with room for a folding mirror, 10.08 mm F/2.39, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 8
EPD = 0.5  # no value depends on it
DISTANCE = 757.659  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6329e-07, 8.8081e-10, -5.7917e-13, -9.2387e-17, 1.4153e-19, -2.7383e-23),
    2: (-0.6, 1.7372e-06, -1.4922e-09, 6.9657e-12, 4.7138e-15, -1.014e-17, -1.2935e-20),
    3: (-112.6, -4.9706e-06, -2.3089e-09, 4.129e-12, 6.3611e-15, -8.5788e-18, 4.9547e-22),
    4: (-0.4, -9.5107e-06, -1.1104e-08, -2.1062e-12, 2.8865e-14, 3.7704e-17, -1.079e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.2403, 4.67, 1.49378),  # 1
    (21.0583, 27.64496, None),
    (-683.1154, 4.0, 1.49378),
    (22.0582, 43.41221, None),
    (283.8626, 8.0, 1.76076),  # 5
    (-69.0131, 33.34872, None),
    (0.0, 24.363, None),
    (0.0, 6.0, None),
    (0.0, 15.43399, None),
    (-225.2536, 8.6, 1.49845),  # 10
    (-17.746, 1.4, 1.79196),
    (-42.0341, 3.67465, None),
    (47.7023, 8.5, 1.49845),
    (-50.3413, 0.3, None),
    (51.0, 1.7, 1.79196),  # 15
    (19.1644, 12.0, 1.49845),
    (-79.236, 3.73, None),
    (0.0, 25.0, 1.51825),
    (0.0, 0.22, None),
    (0.0, 3.0, 1.46618),  # 20
    (0.0, 5.77146, None),  # 21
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
out["element_4"] = 1 / focal_length(build(ROWS[9:11], first=10))
out["element_5"] = 1 / focal_length(build(ROWS[10:12], front=1.49845, first=11))
out["element_6"] = 1 / focal_length(build(ROWS[12:14], first=13))
out["element_7"] = 1 / focal_length(build(ROWS[14:16], first=15))
out["element_8"] = 1 / focal_length(build(ROWS[15:17], front=1.79196, first=16))
print(json.dumps(out))
