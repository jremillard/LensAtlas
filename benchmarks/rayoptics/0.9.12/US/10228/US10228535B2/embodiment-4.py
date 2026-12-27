"""US10228535B2/embodiment-4: wide-angle lens, 6 elements, 1.9 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.9 / 1.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.253, 0.8, (1.818, 23.8)),  # 1
    (2.428, 1.842, None),
    (-16.317, 2.266, (1.509, 64.2)),
    (6.324, 0.472, None),
    (32.577, 0.909, (1.618, 23.5)),  # 5
    (27.311, 0.691, None),
    (10.227, 1.998, (1.818, 23.8)),
    (-3.825, -0.006, None),
    (0.0, 2.162, None),  # 9: stop
    (8.297, 2.152, (1.818, 23.8)),  # 10
    (-7.723, 0.313, None),
    (-3.62, 0.6, (1.818, 23.8)),
    (-7.233, 0.5, None),
    (0.0, 0.4, (1.509, 64.2)),
    (0.0, 0.901, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (29.986, 2.3805e-03, 3.6523e-04, -2.2083e-04, -2.704e-05, 5.9511e-19, -5.0706e-21, -8.4709e-23),
    6: (30.0, 1.3743e-02, 1.3247e-03, -5.6953e-05, -3.2601e-05, -5.3066e-19, 9.1345e-21, 6.7187e-23),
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
