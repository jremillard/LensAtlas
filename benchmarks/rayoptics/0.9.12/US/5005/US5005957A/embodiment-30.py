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

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.012829, -0.0061773, -2.056e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.0, 1.0, 1.78471),  # 1
    (1.8724, 1.2, None),
    (0.0, 6.7, 1.8061),
    (0.0, 8.0, 1.8061),
    (-7.13, 2.0, None),  # 5
    (9.156, 5.0, 1.51633),
    (-6.031, 1.5, 1.84666),
    (-95.731, 3.0, None),
    (29.433, 5.0, 1.51633),
    (0.0, 12.9381, 1.51633),  # 10
    (-40.998, 44.0, None),
    (31.9122, 4.511, 1.51602),
    (-13.6341, 2.0, 1.7495),
    (-35.8745, 25.62, None),
    (0.0, 25.62, None),  # 15
    (35.8745, 2.0, 1.7495),
    (13.6341, 4.511, 1.51602),
    (-31.9122, 40.95, None),
    (50.9974, 22.3, 1.51633),
    (-50.9974, 40.95, None),  # 20
    (31.9122, 4.511, 1.51602),
    (-13.6341, 2.0, 1.7495),
    (-35.8745, 51.24, None),
    (35.8745, 2.0, 1.7495),
    (13.6341, 4.511, 1.51602),  # 25
    (-31.9122, 72.9351, None),
    (57.406, 1.0, 1.80518),
    (16.325, 4.5, 1.66998),
    (-21.962, -995.3179, None),  # 29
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
