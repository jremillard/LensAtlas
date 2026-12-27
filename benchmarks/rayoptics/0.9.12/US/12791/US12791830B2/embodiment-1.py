"""US12791830B2/embodiment-1: miniature camera lens, 5 elements, 0.833 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.833 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -4.944, None),  # 1: stop
    (8.014, 0.6, (1.9108, 35.25)),
    (2.072, 0.683, None),
    (1.08, 0.571, (1.5444, 55.82)),
    (0.627, 1.473, None),  # 5
    (-4.838, 0.755, (1.6613, 20.37)),
    (-1.577, 0.803, None),
    (2.893, 0.4, (1.6613, 20.37)),
    (1.188, 0.0, None),
    (1.188, 1.041, (1.5444, 55.82)),  # 10
    (-1.359, 1.324, None),
    (0.0, 0.21, (1.5233, 54.52)),
    (0.0, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-1.0375, 1.8323e-01, -2.1284e-01, 3.9976e-01, -5.8386e-01, 4.278e-01, -1.7345e-01, 4.0246e-02, -5.0341e-03, 2.6406e-04),
    5: (-1.5894, 8.5413e-01, -6.3563e-01, 8.5919e-01, -2.8701e+00, 4.1012e+00, -2.9438e+00, 1.1485e+00, -2.3268e-01, 1.9071e-02),
    6: (-10.552, 5.6484e-02, -6.2694e-02, 1.8574e-01, -2.8794e-01, 2.2561e-01, -7.4119e-02, -5.3055e-03, 9.2509e-03, -1.6162e-03),
    7: (-4.4364, -1.1058e-02, -9.8479e-03, 7.8703e-02, -2.0424e-01, 2.8362e-01, -2.2565e-01, 1.044e-01, -2.6502e-02, 2.8836e-03),
    8: (-21.986, 3.1783e-01, 5.5479e-02, -5.1333e+00, 3.6893e+01, -1.7397e+02, 5.6012e+02, -1.1729e+03, 1.4271e+03, -7.5666e+02),
    9: (-0.2199, 1.2657e+00, -1.2733e+00, -3.353e+00, 2.1133e+01, -9.8371e+01, 3.0865e+02, -5.6654e+02, 5.4891e+02, -2.1926e+02),
    10: (-0.2199, 1.2657e+00, -1.2733e+00, -3.353e+00, 2.1133e+01, -9.8371e+01, 3.0865e+02, -5.6654e+02, 5.4891e+02, -2.1926e+02),
    11: (-0.9295, 6.286e-02, -6.0132e-01, 4.6371e+00, -2.0955e+01, 5.9948e+01, -1.1064e+02, 1.2951e+02, -8.7926e+01, 2.6656e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
