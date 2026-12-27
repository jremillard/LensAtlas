"""US8760776B2/embodiment-3: miniature camera lens, 4 elements, 1.83 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.83 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.078, None),  # 1: stop
    (0.72463, 0.343, (1.544, 55.9)),
    (-100.0, 0.066, None),
    (-2.56926, 0.2, (1.634, 23.8)),
    (3.4346, 0.174, None),  # 5
    (-1.61498, 0.4, (1.544, 55.9)),
    (-0.37054, 0.03, None),
    (-57.9336, 0.204, (1.544, 55.9)),
    (0.4288, 0.3, None),
    (0.0, 0.2, (1.516, 64.1)),  # 10
    (0.0, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.370606, 2.19841e-01, -1.86193e+00, 2.26117e+01, -1.21274e+02, 0.0, 0.0, 0.0),
    3: (50.0, -3.3878e-01, -6.06126e+00, -2.60398e+00, -4.85774e+01, 0.0, 0.0, 0.0),
    4: (-85.5572, -9.26431e-01, -3.84226e+00, -2.84407e+01, 1.88018e+02, -3.98092e+02, 0.0, 0.0),
    5: (45.7407, 5.99411e-01, -3.8088e+00, 9.70473e+00, 0.0, 0.0, 0.0, 0.0),
    6: (10.639, 6.43464e-01, 1.36802e+00, 3.25201e+01, -3.82892e+02, 1.6981e+03, -3.50412e+03, 2.67828e+03),
    7: (-4.02058, -5.89641e-01, 1.47079e+00, 1.66711e+01, -4.574e+01, -2.93148e+01, 1.80996e+02, -1.48883e+02),
    8: (1.0, -7.45617e-01, 2.44634e+00, -4.27448e+00, 6.21852e+00, -7.00715e+00, 4.72589e+00, -1.3508e+00),
    9: (-8.00044, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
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
