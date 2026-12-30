"""Projection system with three curved mirrors, 8 lenses, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, 3.044e-06, -4.303e-10, 1.18e-11, 0.0, 0.0),
    14: (-0.344, 6.327e-07, -6.008e-09, -4.187e-12, 0.0, 0.0),
    17: (-0.9733, 3.037e-07, -3.296e-09, 0.0, 0.0, 0.0),
    18: (0.0, 1.068e-06, -9.028e-10, 0.0, 0.0, 0.0),
    19: (-0.8852, 3.962e-07, 0.0, 0.0, 1.34e-17, -4.737e-21),
    21: (-1.813, -1.084e-08, 1.19e-12, 1.026e-16, 9.909e-21, -4.067e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 40.0, 1.516),  # 1
    (0.0, 3.96, None),
    (62.8, 4.0, 1.713),
    (-170.5, -0.01, None),
    (51.65, 4.14, 1.606),  # 5
    (120.31, 15.07, None),
    (36.76, 6.0, 1.595),
    (-34.5, 1.38, 1.883),
    (43.67, 5.83, None),
    (0.0, 2.82, None),  # 10
    (-451.42, 5.0, 1.497),
    (-44.49, 14.67, None),
    (104.08, 10.46, 1.595),
    (-33.99, 2.31, None),
    (-25.21, 2.0, 1.883),  # 15
    (-74.55, 14.21, None),
    (-50.86, 5.57, 1.883),
    (-34.24, 218.7, None),
    (-83.28, -125.8, "mirror"),
    (221.56, 109.97, "mirror"),  # 20
    (189.72, -807.6, "mirror"),  # 21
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
