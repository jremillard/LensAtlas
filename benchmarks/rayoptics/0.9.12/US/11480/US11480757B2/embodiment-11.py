"""US11480757B2/embodiment-11: telephoto lens, 3 elements, 28.21 mm, f/3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.21 / 3.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.264, 0.914, (1.544, 56)),  # 1
    (10.084, 0.309, None),
    (5.979, 1.454, (1.66, 20.4)),
    (4.051, 1.11, None),
    (17.61, 1.1, (1.804, 46.6)),  # 5
    (-131.344, -0.042, None),
    (0.0, 5.042, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.838, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.97051, -1.9165e-04, -1.7569e-05, 3.3337e-06, -1.3219e-08, -4.2735e-08, 3.2954e-09, -7.5405e-11),
    2: (0.0, -1.9884e-03, 5.1766e-04, -8.2833e-05, 8.1467e-06, -5.0992e-07, 1.8528e-08, -2.9476e-10),
    3: (0.0, -2.576e-03, 5.8983e-04, -1.0164e-04, 1.0095e-05, -5.9833e-07, 1.9829e-08, -2.8554e-10),
    4: (0.0, -2.7321e-03, 2.2602e-04, -6.9616e-05, 9.3202e-06, -8.0583e-07, 3.954e-08, -9.1013e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
