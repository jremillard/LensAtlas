"""Projection lens for chip making with a half-silvered mirror, 193 nm, 10x, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 492.0402  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.4964e-07, -1.5511e-10, 5.5612e-14, -1.849e-16),
    11: (0.0, -6.4218e-10, -8.7217e-13, -8.7864e-16, 7.1696e-19),
    13: (0.0, -6.4218e-10, -8.7217e-13, -8.7864e-16, 7.1696e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.9574, 9.7738, 1.5603),  # 1
    (297.6566, 0.4, None),
    (49.2496, 8.0, 1.5603),
    (38.8156, 22.8357, None),
    (0.0, 10.0, None),  # 5
    (0.0, 5.0, 1.5603),
    (-6289.704, 16.158, None),
    (-37.1784, 9.0, 1.5603),
    (-43.959, 0.5, None),
    (-70.5974, 25.7923, 1.5603),  # 10
    (-71.16425, -25.7923, "mirror"),
    (-70.5974, 25.7923, "mirror"),
    (-71.16425, 2.5, None),  # 13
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
