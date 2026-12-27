"""US9176300B2/embodiment-5: wide-angle lens, 6 elements, 2.2 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.2 / 1.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.136, 0.5, (1.544, 55.9)),  # 1
    (2.016, 2.665, None),
    (-4.337, 2.008, (1.64, 23.3)),
    (-3.544, 0.05, None),
    (0.0, 0.436, None),  # 5: stop
    (5.416, 1.359, (1.544, 55.9)),
    (-2.62, 0.607, None),
    (-6.136, 0.5, (1.847, 23.8)),
    (2.857, 0.005, None),
    (2.857, 1.988, (1.804, 46.5)),  # 10
    (-5.039, 0.158, None),
    (4.107, 0.4, (1.64, 23.3)),
    (2.617, 0.891, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.134, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.1541, 3.8522e-04, -5.1583e-06, -6.7867e-07, 9.0395e-08, 0.0, 0.0),
    2: (-0.60673, 4.6191e-03, -4.685e-04, 3.8253e-04, -5.4389e-05, 0.0, 0.0),
    3: (1.6408, -7.713e-03, 4.7042e-04, 6.0696e-04, -3.7312e-05, 0.0, 0.0),
    4: (-4.3443, 2.5786e-03, 1.4324e-03, 2.7411e-04, 3.5038e-04, 0.0, 0.0),
    6: (1.5634, 5.9646e-03, -2.9956e-03, 5.4099e-04, -3.872e-05, 0.0, 0.0),
    7: (0.012433, 1.93e-03, 1.031e-03, -1.4537e-04, 5.3552e-05, 0.0, 0.0),
    12: (-16.503, -3.4957e-02, -1.0512e-02, 5.8275e-03, -1.742e-03, 2.9026e-04, -1.8684e-05),
    13: (-1.7156, -5.4877e-02, 5.3837e-03, 1.2855e-03, -5.399e-04, 9.4559e-05, -6.0587e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
