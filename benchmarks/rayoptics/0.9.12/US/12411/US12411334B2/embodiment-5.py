"""Headset eyepiece, 3 elements, 18.17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.91  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.24483, -1.3939e-05, 2.3663e-09, -3.1998e-10, -1.0722e-12, 5.0972e-15, 4.5081e-18, -8.9487e-20),
    3: (0.03644, -1.3675e-05, -7.181e-08, -3.7038e-10, -1.2803e-12, -2.4952e-15, -8.4687e-18, 1.2044e-20),
    4: (-0.053088, -3.8894e-06, -8.5553e-09, -2.5552e-11, 4.4043e-13, -1.4351e-16, -6.0146e-18, 6.266e-20),
    5: (-63.63, -8.0253e-06, -2.6639e-08, 4.126e-11, 4.1232e-13, 9.0535e-16, 4.0754e-19, -8.9767e-23),
    10: (-1.2456, 5.976e-06, 1.2082e-08, -1.1398e-11, 8.5732e-13, -4.6428e-16, -4.7947e-17, 2.7543e-19),
    16: (-1.2456, 5.976e-06, 1.2082e-08, -1.1398e-11, 8.5732e-13, -4.6428e-16, -4.7947e-17, 2.7543e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, None),  # 1
    (16.833, 4.979, 1.544),
    (17.373, 1.204, None),
    (24.044, 4.664, 1.544),
    (102.772, 2.0, None),  # 5
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),
    (0.0, 0.1, 1.533),
    (0.0, 5.784, 1.544),
    (-66.43, -5.784, "mirror"),  # 10
    (0.0, -0.1, 1.533),
    (0.0, -0.1, 1.533),
    (0.0, 0.1, "mirror"),
    (0.0, 0.1, 1.533),
    (0.0, 5.784, 1.544),  # 15
    (-66.43, 4.87, None),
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
