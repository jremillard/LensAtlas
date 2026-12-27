"""US10649179B2/embodiment-4: wide-angle lens, 6 elements, 1.77 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.77 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.318, 0.28, (1.545, 56.1)),  # 1
    (1.885, 0.591, None),
    (0.0, -0.383, None),
    (0.862, 0.465, (1.582, 30.2)),
    (1.279, 0.29, None),  # 5
    (0.0, 0.018, None),  # 6: stop
    (9.593, 0.469, (1.534, 55.9)),
    (-2.024, 0.089, None),
    (2.865, 0.524, (1.545, 56.1)),
    (-1.166, 0.099, None),  # 10
    (-0.625, 0.27, (1.66, 20.4)),
    (-1.255, 0.315, None),
    (1.079, 0.773, (1.544, 56)),
    (1.088, 0.45, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 2.8488e-01, -1.6235e-01, 7.4425e-02, -2.3042e-02, 4.2203e-03, -3.3296e-04, 0.0),
    2: (-25.038, 1.0572e-01, 3.2892e-01, -1.3769e-01, -3.8753e-02, 5.6968e-03, 4.9449e-03, 0.0),
    4: (-2.5648, -3.8153e-02, 2.6363e-01, 1.5027e+00, -3.0127e+00, 1.6102e+00, 0.0, 0.0),
    5: (-39.36, 2.2321e+00, -1.3243e+01, 7.1932e+01, -2.0259e+02, 2.4148e+02, 0.0, 0.0),
    7: (-90.0, -2.4425e-01, 1.6361e-01, -5.9417e+00, 1.9564e+01, -3.2067e+01, 0.0, 0.0),
    8: (-36.221, -1.8935e+00, 5.3206e+00, -1.7236e+01, 3.5471e+01, -3.4817e+01, 0.0, 0.0),
    9: (-90.0, -6.8478e-01, 7.1244e-01, -1.5332e+00, 8.8018e+00, -1.6266e+01, 9.5887e+00, 0.0),
    10: (-16.661, -1.1984e+00, 2.1423e+00, 1.2697e+00, -1.6061e+01, 2.7444e+01, -1.5469e+01, 0.0),
    11: (-1.3824, 5.2788e-02, 2.5907e+00, -3.7899e+00, -7.2088e+00, 2.0042e+01, -1.3419e+01, 0.0),
    12: (-5.6331, -7.4019e-01, 4.2653e+00, -9.2112e+00, 1.1092e+01, -7.8849e+00, 3.1315e+00, -5.4534e-01),
    13: (-10.237, -2.4818e-01, 3.0055e-01, -3.383e-01, 2.3983e-01, -9.3228e-02, 1.8615e-02, -1.5061e-03),
    14: (-6.3013, -1.1252e-01, 8.2989e-02, -5.5403e-02, 2.3862e-02, -6.3738e-03, 9.3319e-04, -5.5305e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
