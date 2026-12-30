"""Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.56 mm, f/2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.00361, 0.00934, -0.018, 0.024, -0.011),
    3: (0.0, 0.036, 0.048, -0.054, 0.08, -0.021),
    4: (-4.257, -0.173, -0.027, -0.024, 0.09, -0.012),
    5: (-3.782, -0.268, 0.209, -0.181, 0.09, -0.014),
    6: (0.371, -0.141, 0.086, -0.027, 0.00379, -0.000183),
    7: (-6.861, -0.076, 0.031, -0.00613, 0.000246, 2.95e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.21, None),  # 1
    (1.744, 1.25, 1.5835),
    (3.63, 0.78, None),
    (-1.767, 0.79, 1.6176),
    (-0.87, 0.06, None),  # 5
    (3.636, 0.5, 1.6176),
    (1.039, 0.4, None),
    (0.0, 0.3, 1.508),
    (0.0, 0.38, None),
    (0.0, 0.4, 1.508),  # 10
    (0.0, 0.125, None),  # 11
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
