"""Rigid endoscope with relay lenses and eyepiece, 17 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-34.9147, 0.0038319, -7.736e-05, 1.4079e-09, -8.7328e-29),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.46, 1.0, 1.78471),  # 1
    (2.7218, 1.2, None),
    (0.0, 15.0, 1.788),
    (-7.6691, 0.2003, None),
    (24.2126, 4.5, 1.60311),  # 5
    (-5.0, 1.483, 1.84666),
    (-18.693, 5.61, None),
    (12.2983, 5.0, 1.5168),
    (0.0, 13.0, 1.5168),
    (-29.0938, 43.9999, None),  # 10
    (69.2137, 4.511, 1.5168),
    (-14.3232, 2.0, 1.66446),
    (-29.8775, 25.62, None),
    (0.0, 25.62, None),
    (29.875, 2.0, 1.66446),  # 15
    (14.3232, 4.511, 1.5168),
    (-69.2137, 40.95, None),
    (59.9772, 22.3, 1.5168),
    (-59.9772, 40.95, None),
    (69.2137, 4.511, 1.5168),  # 20
    (-14.3232, 2.0, 1.66446),
    (-29.8775, 51.24, None),
    (29.875, 2.0, 1.66446),
    (14.3232, 4.511, 1.5168),
    (-69.2137, 73.5603, None),  # 25
    (108.6187, 1.9869, 1.78472),
    (16.4237, 4.5, 1.66998),
    (-19.312, -995.6596, None),  # 28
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
out["f_objective"] = focal_length(build(ROWS[0:10], first=1))
print(json.dumps(out))
