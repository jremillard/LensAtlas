"""Projection lens, 12 elements, 16.37 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.6e-05, -1.32e-07, -2.44e-09, 2.4e-10),
    15: (4.015223, 7.11e-05, 1.31e-07, -2.09e-08, 5.66e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (189.5887, 2.768826, 1.541),  # 1
    (-189.5823, 0.1, None),
    (47.71453, 1.8, 1.713),
    (19.27645, 5.088189, None),
    (-144.819, 1.8, 1.516),  # 5
    (25.97957, 4.772428, None),
    (-30.99031, 1.2, 1.678),
    (59.44151, 6.658378, None),
    (-453.8342, 4.031445, 1.743),
    (-28.59665, 0.1, None),  # 10
    (28.27968, 3.697535, 1.723),
    (170.7409, 25.39199, None),
    (0.0, 3.571922, None),
    (77.42437, 2.446734, 1.515),
    (-25.92515, 0.1112149, None),  # 15
    (169.3135, 4.156581, 1.516),
    (-9.841256, 0.6, 1.785),
    (42.80969, 2.762201, None),
    (-27.1192, 0.8, 1.7),
    (27.11901, 6.498499, 1.497),  # 20
    (-19.36485, 0.1, None),
    (188.5254, 6.544058, 1.847),
    (-23.23343, 1.0, None),
    (0.0, 20.0, 1.516),
    (0.0, 16.0, 1.589),  # 25
    (0.0, 0.65, 1.488),
    (0.0, 4.35, None),  # 27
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
