"""US12271053B2/embodiment-4: wide-angle lens, 4 elements, 2.19 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.19 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.548, 0.58, (1.787, 46.6)),  # 1
    (2.0095, 2.715, None),
    (2.9988, 1.389, (1.787, 46.6)),
    (-7.175, -0.034, None),
    (0.0, 0.774, None),  # 5: stop
    (-2.4986, 1.083, (1.656, 18.4)),
    (-1.9647, 0.05, None),
    (15.514, 0.514, (1.535, 56)),
    (10.3144, 2.0, None),
    (0.0, 0.7, (1.508, 64.2)),  # 10
    (0.0, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (-2.8265, -4.76500775e-02, 2.89228485e-02, -4.74914944e-02, 5.4187808e-02, -2.85891566e-02, 5.84091909e-03),
    7: (-4.81173, -2.85903658e-02, 1.11722607e-02, -4.37850263e-03, 2.37862885e-03, 2.29063333e-05, -1.03536113e-04),
    8: (22.6876, 1.55189214e-02, -9.51119064e-03, 1.3797488e-03, 1.02257057e-03, -2.97627636e-04, 2.26626673e-05),
    9: (10.3939, -3.10408895e-02, 1.60635285e-02, -6.65267645e-03, 1.72322067e-03, -1.46855161e-04, -7.2236936e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
