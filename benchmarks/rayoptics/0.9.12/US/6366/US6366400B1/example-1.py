"""Folded eyepiece with relay lens for a head-mounted display, field 110 degrees, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.59  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.5474e-08, -2.54026e-10, 1.33218e-13, -6.07125e-17),
    6: (0.0, 2.5474e-08, -2.54026e-10, 1.33218e-13, -6.07125e-17),
    8: (0.0, -1.72592e-05, -2.64225e-08, 1.61764e-10, -3.11702e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 16.0, None),  # 1
    (0.0, 2.5, 1.516),
    (0.0, 17.5, None),
    (-43.028, -17.5, "mirror"),
    (0.0, 17.5, "mirror"),  # 5
    (-43.028, 9.0, 1.4914),
    (-53.926, 0.1, None),
    (186.453, 36.0, 1.8487),
    (-30.637, 2.235, None),
    (-26.44, 1.2, 1.7985),  # 10
    (50.518, 0.263, None),
    (69.066, 3.296, 1.7545),
    (-37.064, 0.1, None),
    (59.972, 2.679, 1.7545),
    (-148.94, 0.1, None),  # 15
    (29.13, 22.161, 1.4875),
    (-524.117, 0.1, None),
    (19.53, 9.081, 1.4875),
    (47.511, 0.1, None),
    (18.326, 3.586, 1.6657),  # 20
    (28.709, 5.0, None),  # 21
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
