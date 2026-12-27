"""US9316809B2/embodiment-3: miniature camera lens, 4 elements, 1.97 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.97 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.159, None),  # 1: stop
    (0.749, 0.407, (1.544, 55.9)),
    (2.126, 0.154, None),
    (-2.745, 0.2, (1.64, 23.3)),
    (-2.764, 0.279, None),  # 5
    (-2.297, 0.2, (1.64, 23.3)),
    (200.0, 0.03, None),
    (0.627, 0.324, (1.544, 55.9)),
    (0.653, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.208, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1604, 2.0512e-01, 3.1554e+00, -3.475e+01, 2.0912e+02, -6.1663e+02, 6.6593e+02, 0.0),
    3: (-88.051, 1.1127e+00, -1.6458e+01, 1.6145e+02, -1.1983e+03, 4.554e+03, -6.9693e+03, 0.0),
    4: (-12.113, -5.2386e-01, -1.2974e+01, 1.6586e+02, -1.4235e+03, 6.3032e+03, -1.0416e+04, 0.0),
    5: (-19.752, -1.0364e-01, -9.0172e+00, 8.2146e+01, -4.1782e+02, 1.2232e+03, -1.0666e+03, 0.0),
    6: (-90.0, 2.064e+00, -2.2975e+01, 1.6858e+02, -9.4157e+02, 3.1679e+03, -5.8363e+03, 4.437e+03),
    7: (-1.0, -8.5491e-01, 1.0362e+01, -5.7626e+01, 1.6212e+02, -2.6463e+02, 2.3707e+02, -8.9033e+01),
    8: (-8.8175, -2.0545e+00, 5.0252e+00, -9.0422e+00, 1.2686e+01, -1.1561e+01, 5.8056e+00, -1.2132e+00),
    9: (-1.6809, -2.415e+00, 6.1339e+00, -1.1769e+01, 1.4806e+01, -1.1158e+01, 4.5205e+00, -7.5262e-01),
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
