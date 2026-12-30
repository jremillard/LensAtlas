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
    1: (-8.0, 0.0062003, -7.7437e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.585, 1.0, 1.78471),  # 1
    (1.904, 1.2, None),
    (0.0, 6.7, 1.8061),
    (0.0, 8.0, 1.8061),
    (-7.1302, 2.0, None),  # 5
    (9.1562, 5.0, 1.51633),
    (-6.0314, 1.5, 1.84666),
    (-95.7314, 3.0, None),
    (29.4333, 5.0, 1.5168),
    (0.0, 13.0, 1.5168),  # 10
    (-40.9983, 44.0005, None),
    (36.5571, 4.511, 1.50657),
    (-14.7648, 2.0, 1.7495),
    (-33.5416, 25.62, None),
    (0.0, 25.62, None),  # 15
    (33.5416, 2.0, 1.7495),
    (14.7648, 4.511, 1.50657),
    (-36.5571, 40.95, None),
    (54.9614, 22.3, 1.5168),
    (-54.9614, 40.95, None),  # 20
    (36.5571, 4.511, 1.50657),
    (-14.7648, 2.0, 1.7495),
    (-33.5416, 51.24, None),
    (33.5416, 2.0, 1.7495),
    (14.7648, 4.511, 1.50657),  # 25
    (-36.5571, 73.4215, None),
    (57.4059, 1.0, 1.80518),
    (16.3253, 4.5, 1.66998),
    (-21.9615, -994.4572, None),  # 29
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
