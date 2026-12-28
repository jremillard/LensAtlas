"""US8879169B2/embodiment-7: miniature camera lens, 3 elements, 1.85 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.85 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.023, None),  # 1: stop
    (0.754, 0.6, (1.53, 55.8)),
    (28.571, 0.15, None),
    (-0.669, 0.18, (1.633, 23.4)),
    (-1.076, 0.03, None),  # 5
    (1.308, 0.6, (1.544, 55.9)),
    (1.029, 0.2, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.059, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.609, 3.3977e+00, -2.4662e+01, 1.5043e+02, -4.4466e+02, -7.8028e+01, 0.0),
    3: (0.0, 2.9918e-01, -1.3755e+01, 5.3979e+01, -3.1441e+02, 5.5494e+02, 0.0),
    4: (0.18291, 4.0789e+00, -3.9511e+01, 1.9206e+02, -7.0922e+02, 8.8324e+02, 0.0),
    5: (-9.5849, -2.3312e-01, 2.0008e+00, -1.8627e+01, 1.7973e+02, -3.5535e+02, 0.0),
    6: (-40.148, -1.6238e+00, 3.2805e+00, -1.6186e+00, -1.0272e-01, -4.524e-01, -1.989e+00),
    7: (-10.257, -4.4915e-01, 5.7265e-01, -4.699e-01, 2.6699e-03, 2.4833e-01, -1.3839e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
