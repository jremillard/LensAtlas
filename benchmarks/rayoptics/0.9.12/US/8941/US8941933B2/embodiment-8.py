"""US8941933B2/embodiment-8: miniature camera lens, 4 elements, 1.6 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.6 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.072, None),  # 1: stop
    (0.748, 0.398, (1.544, 55.9)),
    (23.375, 0.174, None),
    (-1.126, 0.194, (1.64, 23.3)),
    (1.87, 0.029, None),  # 5
    (1.771, 0.287, (1.535, 55.7)),
    (-0.942, 0.025, None),
    (0.804, 0.315, (1.535, 55.7)),
    (0.513, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.27644, -1.9916e-01, -1.36e+00, 4.0426e+00, -1.1494e+02, 8.0418e+02, -3.3228e+03, 0.0),
    3: (10.0, -1.2633e+00, -1.5653e+00, -5.3817e+00, -3.8963e+02, 3.2924e+03, -7.9165e+03, 0.0),
    4: (-20.0, -7.4225e+00, 6.8835e+01, -7.8533e+02, 5.5272e+03, -1.7681e+04, 1.9698e+04, 0.0),
    5: (-16.522, -5.0219e+00, 1.7226e+01, -5.9324e+01, 2.5872e+02, -2.3396e+02, -1.0223e+01, 0.0),
    6: (-20.0, 1.5749e+00, -5.1558e+01, 5.9216e+02, -4.066e+03, 1.6628e+04, -3.7536e+04, 3.5644e+04),
    7: (-1.6122, -6.7679e-01, 1.5181e+01, -5.5771e+01, 9.3321e+01, -8.0322e+01, 3.7593e+01, -1.58e+01),
    8: (-5.8802, -4.7107e+00, 1.7231e+01, -3.716e+01, 7.1016e+01, -1.1636e+02, 1.1734e+02, -4.9898e+01),
    9: (-3.6843, -2.4236e+00, 8.1334e+00, -2.055e+01, 3.5607e+01, -4.0262e+01, 2.6392e+01, -7.4548e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
