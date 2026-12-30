"""Disc lens for direct laser light, NA 0.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 800.0  # nm
STOP = 2  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 0.067  # of the object
OBJECT_INDEX = 1.49

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.14089, -0.057431, -0.05626, -0.0018309),
    4: (0.0, 0.14537, -0.31199, 0.00095588, 4.0854e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.293, None),  # 1
    (1.2169, 0.007, 1.51539),
    (1.2169, 1.333, 2.05),
    (-3.3292, 0.487, None),
    (0.0, 0.267, 1.57147),  # 5
]


def build(table, distance=1e10, front=1.0):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["m"] = magnification(lens)
print(json.dumps(out))
