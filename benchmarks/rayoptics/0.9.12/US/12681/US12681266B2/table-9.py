"""US12681266B2/table-9: camera lens, 3 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (6.843, 2.646, (1.459, 90.2)),
    (-82.1055, 3.752, None),
    (-4.9166, 1.155, (1.639, 23.5)),
    (-49.5389, 0.343, None),  # 5
    (112.7187, 1.323, (1.661, 20.4)),
    (-11.2769, 0.575, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 14.496, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (2.139, 4.117e-03, 2.203e-04, 4.423e-05, -1.226e-06, -3.83e-07, 1.32e-07, 2.687e-08, -1.996e-09, 4.672e-10),
    5: (0.0, -2.629e-04, -1.703e-05, 1.888e-05, 1.99e-06, 1.631e-07, 1.137e-07, 7.319e-08, 0.0, 0.0),
    6: (0.0, 8.107e-04, 1.663e-04, -1.091e-04, 3.54e-05, -4.746e-06, 8.162e-07, -3.187e-09, -2.132e-09, -8.327e-11),
    7: (-19.3, 3.976e-04, 2.564e-04, -8.718e-05, 2.624e-05, -4.965e-06, 7.533e-07, -3.884e-08, 1.293e-10, 4.167e-11),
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
# From surface 7, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
