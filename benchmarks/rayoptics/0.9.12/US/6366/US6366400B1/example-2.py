"""Folded eyepiece with relay lens for a head-mounted display, field 110 degrees, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.05814e-07, -1.08683e-09, 1.74454e-12, -1.0265e-15),
    6: (0.0, 5.05814e-07, -1.08683e-09, 1.74454e-12, -1.0265e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 16.0, None),  # 1
    (-159.812, 2.5, 1.516),
    (-310.915, 17.5, None),
    (-39.233, -17.5, "mirror"),
    (-310.915, 17.5, "mirror"),  # 5
    (-39.233, 9.0, 1.4914),
    (-40.898, 0.1, None),
    (65.853, 35.685, 1.8484),
    (-29.992, 1.358, None),
    (-17.145, 1.2, 1.7985),  # 10
    (69.284, 0.206, None),
    (91.614, 3.904, 1.7545),
    (-30.686, 0.1, None),
    (133.926, 3.062, 1.7545),
    (-57.212, 0.1, None),  # 15
    (44.381, 16.78, 1.4875),
    (-56.598, 0.1, None),
    (24.701, 12.705, 1.7125),
    (49.723, 0.1, None),
    (25.458, 5.6, 1.757),  # 20
    (35.671, 5.0, None),  # 21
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
