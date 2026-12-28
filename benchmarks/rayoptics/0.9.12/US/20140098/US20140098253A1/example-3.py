"""US20140098253A1/example-3: zoom lens, 12 elements, 11 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 11 / 4

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 2.2514e-05, -6.3808e-08, 4.2156e-11, 1.4451e-13),
    2: (-0.47832, 9.5239e-06, -6.2835e-08, 2.4304e-09, -4.1669e-11),
    17: (0.0, 2.6963e-05, 3.6258e-07, -5.2493e-09, 1.9541e-10),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.214, 2.3, (1.58313, 59.4)),  # 1
    (8.89, 9.13, None),
    (-43.823, 1.2, (1.7725, 49.6)),
    (16.692, 2.56, None),
    (24.841, 3.7, (1.91082, 35.3)),  # 5
    (-110.63, 19.65, None),
    (-130.232, 1.28, (1.6968, 55.5)),
    (-36.876, 3.5, None),
    (0.0, 2.0, None),  # 9: stop
    (11.211, 4.49, (1.51742, 52.4)),  # 10
    (-14.765, 0.8, (1.883, 40.8)),
    (14.95, 0.4, None),
    (11.819, 4.14, (1.53172, 48.8)),
    (-17.101, 0.67, None),
    (31.522, 6.71, (1.497, 81.5)),  # 15
    (-7.227, 0.67, (1.854, 40.4)),
    (-26.546, 1.3, None),
    (43.166, 0.8, (1.834, 37.2)),
    (18.139, 5.78, None),
    (62.546, 6.85, (1.62588, 35.7)),  # 20
    (-12.15, 1.0, (1.83481, 42.7)),
    (-50.363, 11.04, None),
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
