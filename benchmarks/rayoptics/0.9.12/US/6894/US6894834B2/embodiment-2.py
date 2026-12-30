"""Extreme ultraviolet lens with 6 pierced mirrors, 100 times smaller, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it
DISTANCE = 1533.8845  # of the object

ASPHERES = {  # surface: K, A6, A8
    1: (4.236799, -2.34672e-10, 2.25315e-13),
    2: (0.031898, 1.71983e-16, 4.27637e-21),
    3: (381.118675, -2.25582e-12, -7.14313e-16),
    4: (0.414914, 1.39628e-13, -3.22627e-17),
    5: (-0.715112, -2.04954e-16, -6.04643e-22),
    6: (-1.171636, -1.34911e-15, 1.97533e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (68.393137, -447.4711, "mirror"),  # 1
    (464.27626, 558.0315, "mirror"),
    (-1311.5786, -60.5605, "mirror"),
    (117.75012, 376.0924, "mirror"),
    (-681.93752, -265.5321, "mirror"),  # 5
    (538.2392, 305.5553, "mirror"),  # 6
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
