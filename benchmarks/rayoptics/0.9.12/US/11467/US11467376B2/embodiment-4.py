"""US11467376B2/embodiment-4: telephoto lens, 3 elements, 27.73 mm, f/3.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 27.73 / 3.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.117, 2.56, (1.544, 56)),  # 1
    (-44.791, 0.04, None),
    (26.737, 0.5, (1.614, 26)),
    (9.343, 1.915, None),
    (-3.873, 1.475, (1.544, 56)),  # 5
    (-4.886, -1.006, None),
    (0.0, 6.006, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 8.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.9604e-05, 2.6737e-05, -3.098e-07, 1.9227e-08, 0.0, 0.0, 0.0),
    2: (0.0, -1.1807e-03, 2.21e-04, -1.7842e-05, 4.9498e-07, 0.0, 0.0, 0.0),
    3: (0.0, -1.1712e-04, -2.8308e-04, 5.8208e-05, -5.8074e-06, 2.4026e-07, -2.4558e-09, 0.0),
    4: (0.0, 1.0155e-03, -5.3296e-04, 8.3258e-05, -5.2202e-06, -3.1198e-08, 1.0772e-08, 0.0),
    5: (0.0, 1.7034e-03, -1.6263e-04, 1.3914e-04, -2.518e-05, 2.4279e-06, -1.18e-07, 2.3987e-09),
    6: (0.0, 1.3345e-03, -9.0469e-05, 6.6723e-05, -1.1337e-05, 1.0173e-06, -4.5208e-08, 7.8583e-10),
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
