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

ASPHERES = {  # surface: K, A4, A6
    2: (-0.5766, -0.0020021, -3.5366e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.7934, 1.0, 1.78471),  # 1
    (1.7137, 1.2, None),
    (0.0, 6.7, 1.8061),
    (0.0, 8.0, 1.8061),
    (-7.0241, 2.0, None),  # 5
    (9.4781, 5.0, 1.51633),
    (-6.0129, 1.5, 1.84666),
    (-95.6255, 3.0, None),
    (28.7313, 5.0, 1.51633),
    (0.0, 13.0, 1.51633),  # 10
    (-40.998, 44.0, None),
    (34.0398, 4.511, 1.51112),
    (-14.1661, 2.0, 1.7495),
    (-34.5603, 25.62, None),
    (0.0, 25.62, None),  # 15
    (34.5603, 2.0, 1.7495),
    (14.1661, 4.511, 1.51112),
    (-34.0398, 40.95, None),
    (55.5131, 22.3, 1.51633),
    (-55.5131, 40.95, None),  # 20
    (34.0398, 4.511, 1.51112),
    (-14.1661, 2.0, 1.7495),
    (-34.5603, 51.24, None),
    (34.5603, 2.0, 1.7495),
    (14.1661, 4.511, 1.51112),  # 25
    (-34.0398, 73.0902, None),
    (57.406, 1.0, 1.80518),
    (16.325, 4.5, 1.66998),
    (-21.962, -994.8693, None),  # 29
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
