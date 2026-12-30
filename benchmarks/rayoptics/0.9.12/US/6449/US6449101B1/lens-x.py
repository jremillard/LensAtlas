"""Zoom projection lens with a long back focus, F/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d6, d10, d16
    1: (7.0, 11.43, 11.3),
    2: (39.34, 4.95, 17.66),
}

ASPHERES = {  # surface: K, A4, A6
    26: (-1.6967, 2.60377e-07, -1.28585e-09),
}  # fmt: skip


def rows(d6, d10, d16):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (94.64, 8.67, 1.729),  # 1
        (542.47, 0.0, None),
        (75.38, 5.84, 1.804),
        (34.38, 8.67, None),
        (525.1, 2.1, 1.729),  # 5
        (35.98, d6, None),
        (-8984.87, 6.37, 1.816),
        (-74.15, 5.71, None),
        (-200.69, 2.1, 1.606),
        (33.65, d10, None),  # 10
        (164.41, 2.1, 1.532),
        (54.68, 1.81, None),
        (102.23, 8.55, 1.75),
        (-60.44, 0.65, None),
        (-51.73, 10.0, 1.439),  # 15
        (-137.82, d16, None),
        (-145.07, 10.0, 1.487),
        (-37.62, 63.14, None),
        (60.01, 8.68, 1.487),
        (-59.93, 0.0, None),  # 20
        (-59.93, 2.1, 1.835),
        (36.0, 0.0, None),
        (36.0, 10.45, 1.487),
        (-80.02, 0.0, None),
        (59.82, 10.04, 1.487),  # 25
        (-57.29, 51.47138, None),  # 26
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_shift"] = focus(lens)
print(json.dumps(out))
