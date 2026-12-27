"""US12405447B2/embodiment-6: wide-angle lens, 8 elements, 2.3 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.3 / 2.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.8668, 0.8, (1.734, 51.5)),  # 1
    (3.0643, 3.13, None),
    (-3.5445, 0.848, (1.544, 56)),
    (-7.2863, 2.393, None),
    (0.0, 0.058, None),  # 5: stop
    (12.0077, 0.996, (1.667, 48.3)),
    (-7.4624, 0.289, None),
    (16.9052, 1.026, (1.534, 56)),
    (-6.9328, 0.09, None),
    (0.0, 0.01, None),  # 10
    (5.7285, 1.756, (1.734, 51.5)),
    (-6.0912, 0.005, (1.55, 43.9)),
    (-6.0912, 0.6, (1.946, 17.9)),
    (8.0603, 0.332, None),
    (7.5717, 0.36, (1.686, 18.4)),  # 15
    (9.3098, 1.5, None),
    (0.0, 0.7, (1.516, 64.1)),
    (0.0, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-1.210285, 2.23057104e-02, -1.3376919e-03, -2.40355876e-04, 8.9685884e-05, -1.33132343e-05, 9.65291957e-07, -2.78815178e-08, 0.0, 0.0),
    4: (-19.15145, 2.21585544e-02, 1.44967705e-03, -4.56105844e-04, 2.59091923e-05, 5.63203564e-05, -1.47048387e-05, 1.24884935e-06, 0.0, 0.0),
    8: (-90.0, 4.80581698e-03, 1.00619875e-03, -1.31774319e-03, 1.09957179e-03, -5.42490394e-04, 1.55200735e-04, -2.36958169e-05, 1.47854241e-06, 0.0),
    9: (8.302074, 3.95241212e-03, 6.76211766e-04, 3.12024125e-04, -2.15531727e-04, 9.89131464e-05, -2.57014122e-05, 3.6954175e-06, -2.13939542e-07, 0.0),
    15: (-3.256312, -1.23206956e-02, 1.27874773e-03, -1.54740862e-03, 1.32103714e-03, -8.84802508e-04, 3.91767227e-04, -1.07243757e-04, 1.61699274e-05, -1.02968134e-06),
    16: (-2.496643, -2.8327614e-03, -1.28892124e-03, 2.24319707e-03, -1.79946956e-03, 8.66760085e-04, -2.56811732e-04, 4.51266939e-05, -4.2951385e-06, 1.68872161e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 7: 13, 8: 15}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
