"""Projection lens 18 mm for a rear projection screen with a reflective LCD. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.91  # no value depends on it
OBJECT_INDEX = 1.50847

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.4194, -1.28e-05, -2.83e-08, 4.1e-11, -5e-14),
    27: (-1.5309, 4.67e-06, 1.77e-08, -4.57e-12, -2.92e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.8, None),  # 1
    (0.0, 40.0, 1.5168),
    (0.0, 1.5, None),
    (0.0, 2.5, 1.78472),
    (58.57127, 8.8, 1.58913),  # 5
    (-44.27827, 0.5, None),
    (102.6493, 9.4, 1.58913),
    (-34.32682, 2.5, 1.78472),
    (-101.7558, 0.5, None),
    (45.26133, 5.1, 1.5168),  # 10
    (142.304, 17.704, None),
    (0.0, 0.0, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.125, 1.58),
    (0.0, 0.7, 1.5168),  # 15
    (0.0, 0.0, None),
    (0.0, 12.596, None),
    (0.0, 0.0, None),
    (27.40444, 4.0, 1.66446),
    (0.0, 0.125, 1.45),  # 20
    (0.0, 2.65, 1.66446),
    (51.24619, 19.2, None),
    (30.24837, 4.5, 1.4917),
    (33.3, 10.5, None),
    (-14.45517, 6.8, 1.5168),  # 25
    (-35.82717, 1.55, None),
    (-26.2, 4.3, 1.4917),
    (-66.0, 447.0, None),  # 28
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


out = {}
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
print(json.dumps(out))
