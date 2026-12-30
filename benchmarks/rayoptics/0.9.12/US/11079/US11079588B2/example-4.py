"""Relay lens of a rigid endoscope, 8 lenses, NA 0.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 2.0532e-05, 1.31245e-06, -2.73124e-08),
    9: (0.0, -2.0532e-05, -1.31245e-06, 2.73124e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.449, 33.69, 1.58913),  # 1
    (0.0, 2.38, None),
    (19.258, 2.23, 1.51633),
    (-10.902, 0.5, 1.63387),
    (-8.243, 3.03, 1.9027),  # 5
    (-19.416, 2.02, None),
    (0.0, 2.02, None),
    (19.416, 3.03, 1.9027),
    (8.243, 0.5, 1.63387),
    (10.902, 2.23, 1.51633),  # 10
    (-19.258, 2.38, None),
    (0.0, 33.69, 1.58913),
    (-17.449, 5.0, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
