"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.8985639, -4.8519915e-07, 2.5753013e-09, 1.6427386e-11, -1.3797487e-13),
    26: (-0.8448385, -5.2556389e-06, -5.1385261e-08, -2.8134131e-11, 1.8741209e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (75.45096, 1.452936, 1.68893),  # 1
    (51.99102, 6.831234, None),
    (65.36782, 1.199972, 1.805181),
    (44.71786, 12.32042, None),
    (84.18424, 13.84496, 1.761821),  # 5
    (-373.1729, 2.701687, None),
    (80.06479, 6.454946, 1.62299),
    (25.66796, 14.62028, None),
    (-75.34499, 1.200021, 1.572501),
    (41.93828, 16.97976, None),  # 10
    (147.5585, 13.7981, 1.603112),
    (-39.24367, 0.1999986, None),
    (-374.3637, 1.199953, 1.617001),
    (30.37915, 21.39874, None),
    (54.40781, 13.30879, 1.740769),  # 15
    (-376.7471, 5.832303, None),
    (-50.95331, 24.62839, 1.570989),
    (-48.76819, 14.2996, None),
    (-68.19446, 8.924616, 1.7618),
    (36.91444, 5.577453, 1.617001),  # 20
    (-61.6499, 3.667839, None),
    (-311.9814, 2.0, 1.59551),
    (-260.7429, 4.706244, None),
    (57.23223, 16.73519, 1.66422),
    (-126.2804, 48.14733, None),  # 25
    (30.0, 6.0, 1.5168),
    (0.0, 1.1, None),
    (0.0, 2.74, 1.471693),
    (0.0, 1.55086, None),  # 29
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
out["f_front"] = focal_length(build(ROWS[0:25], first=1))
print(json.dumps(out))
