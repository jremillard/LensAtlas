"""US9329361B1/embodiment-2: miniature camera lens, 4 elements, 1.98 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.98 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (1.675, 0.509, (1.544, 55.9)),
    (-3.167, 0.251, None),
    (-1.347, 0.22, (1.641, 22.6)),
    (-4.042, 0.058, None),  # 5
    (-2.249, 0.568, (1.544, 55.9)),
    (-0.596, 0.037, None),
    (1.085, 0.311, (1.535, 56.3)),
    (0.471, 0.336, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (9.0425, -3.8038e-01, -1.3446e+00, 1.3553e+01, -1.5488e+02, 6.8126e+02, -1.2385e+03),
    3: (5.8101, -4.8451e-01, 1.2673e-01, -1.2872e+00, 7.1141e-01, 5.15e+00, -9.9423e+00),
    4: (2.5337, -1.011e+00, 2.292e+00, -4.953e-01, 5.24e+00, -1.6681e+01, 1.8969e+01),
    5: (7.9106, -3.8246e-01, 7.3739e-01, -7.1824e-02, 7.4569e-02, -9.9133e-01, 1.0546e+00),
    6: (5.6523, 7.7067e-01, -1.7237e+00, 1.6371e+00, 1.0412e+00, -3.1193e+00, 2.4544e+00),
    7: (-4.1066, -3.9717e-01, 8.4106e-01, -1.1519e+00, 2.0018e-01, 1.2201e+00, -5.8144e-01),
    8: (-0.88061, -7.3201e-01, 3.3784e-01, 3.6457e-02, -4.4849e-01, 5.4749e-01, -2.2109e-01),
    9: (-3.7748, -2.7248e-01, 1.6867e-01, -8.9784e-02, 2.8915e-02, -2.7625e-03, -9.429e-04),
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
