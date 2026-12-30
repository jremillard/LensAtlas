"""Projection lens, 14 elements, 12.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.52e-06, -5.32e-10, 4.87e-13, -5.77e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.676, 5.95, 1.7725),  # 1
    (30.467, 25.19, None),
    (53.84, 2.5, 1.7725),
    (25.982, 12.23, None),
    (-28.973, 2.9, 1.497),  # 5
    (123.759, 11.53, None),
    (0.0, 8.5, 1.72047),
    (-25.985, 2.05, 1.8081),
    (-55.782, 3.79, None),
    (205.639, 6.95, 1.72825),  # 10
    (-45.047, 2.5, 1.72825),
    (-132.769, 42.34, None),
    (0.0, 19.31, None),
    (158.961, 3.85, 1.48749),
    (-79.516, 1.91, None),  # 15
    (-321.443, 2.0, 1.83481),
    (21.124, 7.45, 1.48749),
    (-46.82, 2.0, None),
    (153.948, 7.25, 1.48749),
    (-19.99, 2.0, 1.83481),  # 20
    (-200.567, 2.0, None),
    (222.965, 9.15, 1.497),
    (-26.49, 2.0, None),
    (-152.455, 3.65, 1.8081),
    (-63.113, 3.1, None),  # 25
    (0.0, 44.02, 1.51633),
    (0.0, 21.0, 1.80518),
    (0.0, 8.193079, None),  # 28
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
