"""Collimator and plastic lens for optical discs, NA 0.5, for one laser wavelength jump. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.57  # no value depends on it
DISTANCE = 6.5012  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.71592, 0.0010355, -3.2119e-05, -1.4308e-06, -4.1876e-07),
    12: (-24.44, -0.00081581, 2.8932e-05, -8.6505e-08, 5.8929e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, 1.50974),  # 1
    (0.0, 2.0, None),
    (-21.00203, 1.5, 1.7603),
    (-7.07861, 0.2, None),
    (22.86752, 1.0, 1.78268),  # 5
    (4.95156, 2.8, 1.7603),
    (-16.85726, 2.1183, None),
    (-11.95837, 1.0, 1.78268),
    (4.95005, 2.3, 1.7603),
    (-47.75759, 10.0, None),  # 10
    (2.76, 3.1, 1.48491),
    (-6.66, 1.0, None),
    (0.0, 1.2, 1.50974),
    (0.0, 1.060103, None),  # 14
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
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_collimator"] = focal_length(build(ROWS[2:10], first=3))
out["f_objective"] = focal_length(build(ROWS[10:12], first=11))
print(json.dumps(out))
