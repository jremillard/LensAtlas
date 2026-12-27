"""US10215955B2/embodiment-7: wide-angle lens, 5 elements, 3.57 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.57 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.482, 0.466, (1.544, 56)),  # 1
    (6.069, 0.12, None),
    (0.0, 0.211, None),  # 3: stop
    (-6.011, 0.517, (1.514, 56.8)),
    (-1.822, 0.04, None),  # 5
    (-100.0, 0.457, (1.66, 20.4)),
    (6.233, 0.563, None),
    (-1.884, 1.228, (1.544, 56)),
    (-1.025, 0.045, None),
    (3.582, 0.931, (1.639, 23.5)),  # 10
    (1.147, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.9704, 6.1591e-03, -1.312e-02, -3.6253e-03, -2.6792e-02, 1.1137e-02, 0.0, 0.0),
    2: (-70.124, 4.8147e-03, -5.7585e-02, -3.2759e-02, 2.4504e-02, 6.5841e-03, 0.0, 0.0),
    4: (-18.737, -5.0512e-02, 3.2492e-02, -3.9496e-01, 9.5664e-01, -1.3244e+00, 7.4507e-01, 0.0),
    5: (-0.45431, -5.1638e-02, -3.1415e-02, 1.4226e-01, -2.9508e-01, 1.5176e-01, 0.0, 0.0),
    6: (-90.0, -1.5234e-01, 5.1472e-02, -7.9267e-02, 4.8961e-02, -5.8112e-02, 1.7585e-02, 0.0),
    7: (-27.254, -8.1687e-02, 1.0983e-02, 8.6757e-04, -4.9529e-03, 1.6482e-03, 0.0, 0.0),
    8: (-0.14992, 9.3388e-03, 2.6294e-02, -8.2433e-02, 8.1864e-02, -3.3892e-02, 6.8015e-03, -5.6587e-04),
    9: (-1.4367, 4.8028e-02, -8.5821e-02, 5.9596e-02, -2.8535e-02, 7.4965e-03, -7.2721e-04, 0.0),
    10: (-0.42051, -5.58e-02, 6.9414e-03, -1.7818e-03, 6.7741e-04, -1.4667e-04, 1.1137e-05, 0.0),
    11: (-4.8612, -2.3923e-02, 3.5015e-03, -4.2243e-04, 4.6542e-05, -5.2106e-06, 3.3392e-07, -7.6775e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
