"""US10228535B2/embodiment-5: wide-angle lens, 6 elements, 1.8 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.8 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.451, 1.339, (1.816, 23.8)),  # 1
    (2.754, 2.083, None),
    (-3.175, 0.8, (1.535, 56)),
    (18.946, 0.431, None),
    (7.386, 0.939, (1.634, 20.4)),  # 5
    (-56.987, 0.159, None),
    (-23.73, 3.693, (1.816, 23.8)),
    (-3.498, 0.509, None),
    (0.0, 0.869, None),  # 9: stop
    (5.703, 2.568, (1.787, 46.5)),  # 10
    (-4.833, 0.209, None),
    (-3.157, 0.6, (1.816, 23.8)),
    (-6.844, 0.5, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 0.901, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, 4.0626e-02, -3.7954e-03, 2.5743e-04, 1.4405e-06, 9.8499e-15, 1.0566e-16, 3.4398e-19),
    4: (0.0, -1.334e-02, 1.8553e-02, -5.2398e-03, 4.0055e-04, -7.7699e-16, -1.515e-18, -4.8026e-19),
    5: (-3.6345, -5.7267e-02, 2.3052e-02, -6.6822e-03, 6.6546e-04, 6.0021e-18, -3.4796e-21, 1.1752e-22),
    6: (-30.0, -7.9164e-03, 1.0448e-02, -2.9067e-03, 6.1688e-04, 2.099e-18, 1.9213e-20, 2.7824e-22),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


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
