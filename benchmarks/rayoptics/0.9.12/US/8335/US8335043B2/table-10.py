"""US8335043B2/table-10: miniature camera lens, 5 elements, 5.43 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.43 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.988658, 0.9, (1.535, 56.3)),  # 1
    (1.522449, 2.66, None),
    (0.0, 0.102, None),  # 3: stop
    (4.283176, 0.524, (1.514, 56.8)),
    (-24.578012, 0.269, None),  # 5
    (9.035901, 1.312, (1.58, 53.7)),
    (-2.107013, 0.243, None),
    (-2.134338, 0.476, (1.65, 21.4)),
    (61.304907, 0.835, None),
    (1.912165, 0.679, (1.633, 23.4)),  # 10
    (1.699974, 0.8, None),
    (0.0, 0.376, (1.517, 64.2)),
    (0.0, 0.765, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.577348, -1.22174e-02, -8.65641e-03, 2.03421e-03, -1.36269e-04, 0.0, 0.0, 0.0),
    2: (-0.955247, -1.84326e-02, -8.733e-03, 4.26018e-03, 6.30886e-05, 0.0, 0.0, 0.0),
    4: (-1.31617, 9.99992e-03, 6.77224e-03, -1.47454e-03, -4.9002e-03, 2.45912e-02, -2.07557e-02, 5.25255e-03),
    5: (36.2229, 4.47757e-03, 2.7695e-02, -3.4848e-02, 3.42719e-02, -8.72849e-03, 0.0, 0.0),
    8: (0.271295, -4.46121e-02, -9.17001e-03, 9.7453e-03, -4.59495e-04, 0.0, 0.0, 0.0),
    9: (-79.8406, -5.3906e-02, 4.72297e-03, -5.91008e-04, 2.07288e-04, 0.0, 0.0, 0.0),
    10: (-10.9161, 6.89266e-03, -1.75589e-03, 8.85263e-04, -4.48212e-04, -2.34337e-05, 9.27757e-06, 0.0),
    11: (-12.9001, -3.46137e-02, 1.28913e-02, -1.53535e-03, -4.41584e-04, 7.80879e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
