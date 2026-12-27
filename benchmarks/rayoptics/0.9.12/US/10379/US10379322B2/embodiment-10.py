"""US10379322B2/embodiment-10: miniature camera lens, 5 elements, 9.5 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 9.5 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.554, None),  # 1: stop
    (2.935, 0.867, (1.544, 55.9)),
    (26.991, 0.32, None),
    (-5.234, 0.389, (1.614, 26)),
    (3.033, 0.416, None),  # 5
    (0.0, 0.196, None),
    (3.092, 0.859, (1.639, 23.3)),
    (-8.086, 0.04, None),
    (-54.926, 0.598, (1.544, 56)),
    (-2.724, 0.04, None),  # 10
    (10.792, 0.403, (1.614, 26)),
    (1.77, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.8, None),
    (0.0, 2.967, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29562, 2.7988e-03, 3.1329e-03, -3.296e-03, 1.1305e-03, -1.885e-04, 0.0, 0.0),
    3: (83.085, 1.2049e-02, -1.6626e-03, 1.7459e-03, -1.5467e-03, 2.2597e-04, 0.0, 0.0),
    4: (-64.819, -1.1675e-01, 1.4083e-01, -8.1947e-02, 2.6576e-02, -4.6722e-03, 3.5104e-04, 0.0),
    5: (-6.0391, -1.2272e-01, 1.2862e-01, -5.423e-02, 5.9852e-03, 3.0529e-03, -1.0763e-03, 1.0067e-04),
    7: (-2.9358, -4.8415e-02, -3.0483e-03, 2.4868e-02, -1.5539e-02, 4.2983e-03, -5.3561e-04, 2.1576e-05),
    8: (-99.0, 3.1104e-02, -1.1789e-01, 1.258e-01, -6.8531e-02, 2.0587e-02, -3.2884e-03, 2.2192e-04),
    9: (-99.0, 7.6887e-02, -1.5267e-01, 1.4059e-01, -6.7408e-02, 1.7249e-02, -2.3291e-03, 1.3811e-04),
    10: (-28.83, 4.793e-03, -7.6366e-02, 1.0349e-01, -6.3044e-02, 1.9828e-02, -3.2068e-03, 2.1316e-04),
    11: (-10.907, 4.709e-02, -1.7122e-01, 2.2494e-01, -1.5589e-01, 5.9201e-02, -1.1671e-02, 9.3454e-04),
    12: (-10.414, 8.8852e-02, -1.4227e-01, 1.5125e-01, -1.0361e-01, 4.2271e-02, -9.2591e-03, 8.3405e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
