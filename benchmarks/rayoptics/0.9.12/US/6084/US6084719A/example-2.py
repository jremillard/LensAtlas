"""Projection lens, 11 elements, 21.28778 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.385, 2.625e-06, -4.855e-10, 3.267e-14, 1.277e-16),
    17: (3.481, -5.925e-06, 1.908e-10, -3.366e-12, -3.604e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (118.655, 4.0, 1.49171),  # 1
    (43.042, 14.92, None),
    (36.775, 2.5, 1.51633),
    (19.166, 26.1, None),
    (-35.84, 1.8, 1.51633),  # 5
    (69.116, 0.56, None),
    (39.16, 6.25, 1.84666),
    (-117.458, 8.4, None),
    (0.0, 2.15, None),
    (-240.4, 4.8, 1.834),  # 10
    (-42.751, 4.35, None),
    (-24.062, 2.0, 1.84666),
    (35.614, 12.7, 1.6968),
    (-35.618, 9.85, None),
    (51.084, 16.3, 1.60311),  # 15
    (-131.572, 12.3, None),
    (65.728, 13.8, 1.49171),
    (-53.45, 2.6, None),
    (-40.268, 2.5, 1.51633),
    (-81.745, 0.2, None),  # 20
    (0.0, 4.9, 1.49),
    (0.0, 18.19747, None),  # 22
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
