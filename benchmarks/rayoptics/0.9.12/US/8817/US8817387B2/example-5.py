"""US8817387B2/example-5: wide-angle lens, 4 elements, 2.11 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.11 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.62, 0.88, (1.593, 68.6)),  # 1
    (1.97, 2.0, None),
    (-7.44, 2.9, (1.531, 56)),
    (-2.59, 0.33, None),
    (0.0, 0.06, None),  # 5: stop
    (11.24, 2.2, (1.618, 63.4)),
    (-1.66, 0.6, (1.847, 23.8)),
    (-3.05, 0.4, None),
    (0.0, 0.8, (1.516, 64.1)),
    (0.0, 3.13, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5, -1.844e-02, 7.22e-04, -1.094e-03, 8.869e-05),
    4: (-5.0, -2.486e-02, 2.156e-03, 1e-04, 0.0),
    6: (-0.85, 6.933e-03, -3.864e-03, 1.831e-03, -2.011e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 7}  # number: front surface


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
