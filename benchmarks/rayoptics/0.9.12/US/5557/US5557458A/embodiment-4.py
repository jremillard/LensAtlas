"""Viewfinder with an eyepiece that tilts, relay lens, 0.5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.00035448, -2.0522e-07, 2.5029e-07),
    8: (0.0, -7.2723e-06, -1.0732e-06, 4.0039e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.4016, 2.0, 1.49241),  # 1
    (-8.8134, 9.5036, None),
    (10.2843, 4.3108, 1.49241),
    (-78.9221, 49.3125, None),
    (38.7422, 2.0, 1.7859),  # 5
    (-10.7392, 1.4053, 1.84666),
    (-35.6242, 0.9979, None),
    (59.4039, 2.9994, 1.49241),
    (79.8355, 60.3531, None),
    (-43.6899, 2.999, 1.49241),  # 10
    (-14.2844, 10.7257, None),
    (16.8927, 5.5407, 1.49241),
    (101.2573, 21.5828, None),  # 13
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
out["front"] = focal_length(build(ROWS[4:9], first=5))
print(json.dumps(out))
