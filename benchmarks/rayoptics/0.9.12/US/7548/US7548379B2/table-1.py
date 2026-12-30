"""Zoom projection lens, 12 elements, 15.88 to 30.6 mm, f/2.29 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d9, d13, d22, d24
    1: (4.26, 25.64, 34.03, 0.4930343),
    2: (3.89, 11.05, 43.48, 0.4834494),
    3: (3.45, 0.79, 56.49, 0.4569393),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.157, 3.9418e-05, -8.5025e-08, 1.0953e-09, -6.49e-12, 2.2059e-14),
    17: (0.0, 2.3654e-05, 1.8523e-08, 3.1479e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d13, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (76.63, 1.95, 1.8061),  # 1
        (16.233, 5.18, None),
        (-38.05, 1.4, 1.8042),
        (25.34, 6.43, 1.53172),
        (-15.821, 0.8, None),  # 5
        (-13.675, 1.35, 1.8042),
        (-42.834, 0.2, None),
        (385.316, 3.04, 1.78472),
        (-30.519, d9, None),
        (-17.384, 1.35, 1.755),  # 10
        (-25.782, 0.2, None),
        (-997.675, 2.17, 1.497),
        (-54.619, d13, None),
        (24.103, 5.76, 1.497),
        (-54.848, 5.75, None),  # 15
        (-37.753, 2.0, 1.801),
        (-66.899, 8.26, None),
        (-245.037, 3.44, 1.6398),
        (-28.535, 0.2, None),
        (-985.783, 3.0, 1.8061),  # 20
        (18.506, 6.77, 1.497),
        (-41.506, d22, None),
        (0.0, 3.0, 1.48745),
        (0.0, d24, None),  # 24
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
