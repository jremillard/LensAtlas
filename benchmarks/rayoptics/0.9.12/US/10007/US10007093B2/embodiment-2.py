"""US10007093B2/embodiment-2: miniature camera lens, 6 elements, 7.42 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.42 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.3, 0.799, (1.535, 55.7)),  # 1
    (10.958, 0.224, None),
    (0.0, 0.132, None),  # 3: stop
    (0.0, 0.5, (1.614, 25.6)),
    (5.297, 0.1, None),  # 5
    (5.659, 1.384, (1.544, 55.9)),
    (-7.882, 0.461, None),
    (-6.18, 0.7, (1.544, 55.9)),
    (-4.083, 0.122, None),
    (177.998, 0.96, (1.614, 25.6)),  # 10
    (-1080.635, 1.417, None),
    (-3.534, 1.0, (1.544, 55.9)),
    (14.284, 1.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.94786, 2.9056e-03, 5.0233e-04, -6.9511e-05, 8.1997e-05),
    2: (1.0, -1.3968e-03, 3.5903e-05, 9.2742e-04, -2.1471e-04),
    4: (-1.0, -1.3448e-02, 5.8741e-03, -1.2047e-03, -1.7962e-04),
    5: (-17.964, -9.7536e-03, 9.73e-03, -2.1961e-03, 1.4001e-04),
    6: (-35.94, 1.0532e-03, -2.6107e-04, 4.6159e-04, -5.3815e-05),
    7: (-3.5869, -9.6388e-03, -3.0651e-03, -7.3642e-05, 4.0617e-05),
    8: (7.2749, 1.3827e-02, -4.9612e-03, 2.8827e-04, 2.2659e-05),
    9: (-12.124, -6.9523e-03, 1.8979e-04, 7.2456e-05, -1.5842e-05),
    10: (-50.0, -9.1443e-03, -2.3912e-03, 5.4658e-04, -6.1468e-05),
    11: (-1.0, -6.8927e-03, -4.4679e-04, 5.6184e-05, -3.6568e-06),
    12: (-1.0562, -1.1636e-02, 3.8062e-06, 1.5243e-05, 2.5144e-06),
    13: (-1.0, -8.0539e-03, 3.8386e-04, -1.0955e-05, 1.5258e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
