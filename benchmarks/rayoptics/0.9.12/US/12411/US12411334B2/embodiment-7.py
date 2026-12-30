"""Headset eyepiece, 3 elements, 19.57 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.98  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -2.3306e-05, -2.6725e-07, 1.9968e-09, -2.361e-11, -4.9339e-14, 1.9228e-15, -1.1411e-17),
    3: (0.0, -0.00019255, 1.4129e-06, -3.9152e-09, -2.9871e-11, 3.8751e-14, 8.2701e-16, 0.0),
    4: (0.0, -0.00019255, 1.4129e-06, -3.9152e-09, -2.9871e-11, 3.8751e-14, 8.2701e-16, 0.0),
    5: (0.0, -3.5158e-05, 1.2565e-07, -4.6121e-10, -4.1219e-12, 8.8672e-15, 1.041e-16, -4.7844e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (-87.167, 7.762, 1.544),
    (-16.051, 0.0, None),
    (-16.051, 2.0, 1.645),
    (-23.678, 0.1, None),  # 5
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),
    (0.0, 12.638, 1.544),
    (-81.316, -12.638, "mirror"),  # 10
    (0.0, -0.1, 1.533),
    (0.0, -0.1, 1.533),
    (0.0, 0.1, "mirror"),
    (0.0, 0.1, 1.533),
    (0.0, 12.638, 1.544),  # 15
    (-81.316, 1.0, None),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),  # 18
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
