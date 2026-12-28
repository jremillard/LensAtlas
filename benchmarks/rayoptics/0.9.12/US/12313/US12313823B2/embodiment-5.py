"""US12313823B2/embodiment-5: wide-angle lens, 5 elements, 0.86 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.86 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -8.233, None),  # 1: stop
    (13.464, 1.0, (1.7125, 50.02)),
    (2.941, 2.315, None),
    (-3.06, 1.042, (1.544, 55.9)),
    (2.999, 2.677, None),  # 5
    (3.339, 1.247, (1.8697, 29.9)),
    (-6.53, 0.334, None),
    (3.446, 0.815, (1.6613, 76.27)),
    (0.626, 0.0, None),
    (0.626, 1.645, (1.544, 55.9)),  # 10
    (-2.746, 0.5, None),
    (0.0, 0.4, (1.5233, 54.52)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.5168, 64.17)),
    (0.0, 0.199, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-47.071, 3.0611e-02, -6.6133e-03, 1.9298e-04, 2.4398e-04, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (2.1906, 1.9822e-01, -2.2371e-01, 2.4851e-01, -1.8754e-01, 8.2815e-02, -1.8832e-02, 1.6342e-03),
    8: (0.24244, -5.3074e-02, 4.8626e-02, -1.2358e-01, 1.8772e-01, -1.5125e-01, 5.7395e-02, -8.3677e-03),
    9: (-0.75973, -2.3356e-01, 6.7644e-02, 1.3177e-01, -6.8367e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    10: (-0.75973, -2.3356e-01, 6.7644e-02, 1.3177e-01, -6.8367e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    11: (-7.2671, 4.7968e-02, -1.1986e-01, 2.1027e-01, -1.9767e-01, 1.0371e-01, -2.8589e-02, 3.1232e-03),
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
