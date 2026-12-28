"""US7554753B2/embodiment-1: fisheye lens, 9 elements, 10 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 10 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, -3.78755e-05, -4.60162e-07, 1.48948e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.23704, 2.77778, (1.5168, 64.103)),  # 1
    (12.2218, 4.27778, None),
    (25.90845, 1.75926, (1.5168, 64.103)),
    (6.49838, 2.42593, None),
    (29.40826, 1.85185, (1.620409, 60.14)),  # 5
    (5.03538, 2.77778, (1.6727, 32.17)),
    (11.16088, 1.2963, None),
    (0.0, 0.37037, None),  # 8: stop
    (38.92748, 5.46296, (1.603001, 65.416)),
    (-10.38628, 1.85185, None),  # 10
    (-66.43942, 3.7037, (1.744, 45.001)),
    (-16.66667, 1.85185, (1.7552, 27.613)),
    (16.04655, 9.62963, (1.60311, 60.645)),
    (-14.98036, 0.37037, None),
    (16.05721, 11.11111, (1.5168, 64.103)),  # 15
    (65.29879, 4.0, None),
    (0.0, 4.3694, (1.5168, 64.103)),
    (0.0, 2.67944, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
