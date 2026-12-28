"""US12313823B2/embodiment-3: wide-angle lens, 5 elements, 0.955 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.955 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -7.965, None),  # 1: stop
    (12.342, 1.0, (1.6886, 52.1)),
    (2.905, 2.252, None),
    (-6.921, 0.7, (1.544, 55.9)),
    (1.731, 2.178, None),  # 5
    (3.433, 1.639, (1.8986, 21.88)),
    (-9.208, 0.121, None),
    (3.223, 0.7, (1.6613, 76.27)),
    (0.658, 0.0, None),
    (0.658, 1.561, (1.544, 55.9)),  # 10
    (-2.137, 0.5, None),
    (0.0, 0.4, (1.5233, 54.52)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.5168, 64.17)),
    (0.0, 0.659, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-90.0, 3.2078e-02, -8.6737e-03, 5.0947e-04, 2.2766e-04, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (-0.037431, 1.155e-01, -1.5271e-01, 2.1083e-01, -1.8102e-01, 8.2815e-02, -1.8832e-02, 1.6342e-03),
    8: (-4.6439, -3.014e-02, 3.5109e-02, -1.0336e-01, 1.743e-01, -1.5125e-01, 5.7395e-02, -8.3677e-03),
    9: (-0.68018, -2.2182e-01, -1.4676e-01, 3.8488e-01, -8.4103e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    10: (-0.68018, -2.2182e-01, -1.4676e-01, 3.8488e-01, -8.4103e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    11: (-1.5826, 3.1419e-02, -6.3135e-02, 1.5606e-01, -1.7839e-01, 1.0371e-01, -2.8589e-02, 3.1232e-03),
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
