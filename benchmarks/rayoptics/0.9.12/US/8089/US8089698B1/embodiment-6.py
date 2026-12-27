"""US8089698B1/embodiment-6: wide-angle lens, 4 elements, 0.49 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.49 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.09, 2.15, (1.543, 56.5)),  # 1
    (0.55012, 1.798, None),
    (1.7732, 2.557, (1.634, 23.8)),
    (-31.8267, 0.279, None),
    (0.0, 0.101, None),  # 5: stop
    (-563.2503, 0.5, (1.583, 30.2)),
    (227.3873, 0.05, None),
    (1.49852, 0.765, (1.544, 55.9)),
    (-1.06874, 0.273, None),
    (0.0, 0.7, (1.517, 64.2)),  # 10
    (0.0, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (5.96032, -8.41174e-04, 8.05109e-06, 4.43143e-08, -7.48853e-10),
    2: (-0.921045, -1.09244e-01, 1.59683e-02, 2.92554e-03, -1.3959e-04),
    3: (-0.0129992, -1.56519e-02, 4.97525e-03, 9.53285e-04, 0.0),
    4: (-401.709, 1.22624e-01, -1.46459e-01, 2.06574e-01, -3.3119e-04),
    6: (0.0, -7.31884e-02, -4.84289e-01, 3.15253e+00, 1.66493e-02),
    7: (-19160.2, -2.89925e-01, -1.60077e-01, 1.38228e-01, -1.3813e-01),
    8: (0.0, -1.88957e-01, 1.09666e-01, 6.32483e-03, 2.42884e-02),
    9: (0.0, 4.29897e-01, 5.07014e-02, -8.03101e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
