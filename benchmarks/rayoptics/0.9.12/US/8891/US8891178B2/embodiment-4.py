"""US8891178B2/embodiment-4: miniature camera lens, 4 elements, 5.56 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.56 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (6.0326, 0.87, (1.537, 66.97)),  # 1
    (6.8818, 1.028, None),
    (0.0, 0.299, None),  # 3: stop
    (-1.86919, 1.5, 1.537),
    (-3.9131, 0.1, None),  # 5
    (2.27331, 2.5, (1.537, 2.57)),
    (-2.16267, 0.254, None),
    (-1.48522, 1.752, 1.617),
    (-4.4671, 2.0, None),
    (0.0, 0.55, 1.51),  # 10
    (0.0, 1.418, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.78324e-02, -2.77198e-04, 3.29023e-04, -4.88075e-05, 0.0, 0.0),
    2: (-10.0, 3.82209e-02, -3.23085e-03, 3.79112e-03, -1.35041e-03, 0.0, 0.0),
    4: (-1.00535, 5.16948e-02, -4.2372e-02, 3.07797e-02, -2.54888e-02, 1.22684e-02, -2.95526e-03),
    5: (-6.75526, -1.8161e-02, -5.14452e-03, 2.32904e-03, -1.04853e-03, 2.31955e-04, -2.47721e-05),
    6: (-1.3728, -1.61955e-02, 3.58924e-03, -6.47963e-04, 3.14972e-05, 0.0, 0.0),
    7: (-3.0124, 4.95083e-03, 1.9862e-03, -6.2584e-04, 5.14454e-05, 0.0, 0.0),
    8: (-1.90063, 2.75789e-02, -2.92114e-03, 2.177e-04, 1.54204e-06, 0.0, 0.0),
    9: (-7.27942, 1.48217e-02, 1.15813e-03, -2.40348e-04, 7.97357e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 4: 8}  # number: front surface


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
        sm.add_surface(
            [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
        )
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
