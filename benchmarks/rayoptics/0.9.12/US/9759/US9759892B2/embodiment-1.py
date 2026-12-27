"""US9759892B2/embodiment-1: wide-angle lens, 5 elements, 3.68 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.68 / 2.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.649, 1.102, (1.544, 55.9)),  # 1
    (2.497, 1.887, None),
    (-22.763, 3.2, (1.633, 23.4)),
    (-26.941, 0.244, None),
    (-48.942, 2.492, (1.544, 55.9)),  # 5
    (-3.478, -0.519, None),
    (0.0, 3.828, None),  # 7: stop
    (5.998, 2.231, (1.62, 60.3)),
    (-4.503, 0.07, None),
    (-4.311, 0.5, (1.847, 23.8)),  # 10
    (-34.753, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.887, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -1.775e-03, 1.5774e-04, -4.8791e-06, 8.1925e-08, -1.8707e-11),
    2: (-0.089345, -1.6441e-03, -3.3837e-04, 2.6744e-05, -7.5172e-06, -4.1527e-20),
    3: (-23.631, 8.92e-04, -7.9833e-04, 1.5105e-05, -1.1539e-05, 0.0),
    4: (-99.0, 2.1134e-02, -1.6245e-03, -5.1946e-04, 1.4455e-04, 0.0),
    5: (84.772, 1.9684e-02, -3.2573e-03, -8.6478e-05, 7.268e-05, 0.0),
    6: (0.20672, 9.8747e-04, -1.0951e-04, 8.537e-06, -5.2382e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
