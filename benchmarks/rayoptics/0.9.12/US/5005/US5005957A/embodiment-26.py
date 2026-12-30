"""Rigid endoscope with relay lenses and eyepiece, 17 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.0, 0.0070425, -7.7432e-05, 1.4068e-09, -8.7328e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.3185, 1.0, 1.78471),  # 1
    (1.9, 0.9, None),
    (0.0, 6.7, 1.8061),
    (0.0, 8.2, 1.8061),
    (-7.0109, 2.0, None),  # 5
    (11.8936, 5.0, 1.51633),
    (-5.7154, 1.5, 1.84666),
    (-28.9737, 3.0, None),
    (21.471, 5.0, 1.5168),
    (0.0, 13.0, 1.5168),  # 10
    (-98.0103, 44.0004, None),
    (42.4824, 4.511, 1.51633),
    (-15.1077, 2.0, 1.7495),
    (-32.6979, 25.62, None),
    (0.0, 25.62, None),  # 15
    (32.6979, 2.0, 1.7495),
    (15.1077, 4.511, 1.51633),
    (-42.4824, 40.95, None),
    (53.3038, 22.3, 1.5168),
    (-53.3038, 40.95, None),  # 20
    (42.4824, 4.511, 1.51633),
    (-15.1077, 2.0, 1.7495),
    (-32.6979, 51.24, None),
    (32.6979, 2.0, 1.7495),
    (15.1077, 4.511, 1.51633),  # 25
    (-42.4824, 73.8245, None),
    (50.5778, 1.0, 1.80518),
    (15.8191, 4.5, 1.65128),
    (-21.6085, -995.0315, None),  # 29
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
out["f_objective"] = focal_length(build(ROWS[0:11], first=1))
print(json.dumps(out))
