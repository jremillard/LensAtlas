"""US10386605B2/embodiment-4: camera lens, 5 elements, 10 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.413, None),  # 1: stop
    (3.202, 1.676, (1.544, 55.9)),
    (-5.549, 0.222, None),
    (-1.975, 0.832, (1.639, 23.5)),
    (-7.515, 0.148, None),  # 5
    (10.73, 0.915, (1.66, 20.4)),
    (-2.561, 0.1, None),
    (-6.71, 0.5, (1.639, 23.5)),
    (2.508, 0.555, None),
    (4.237, 0.561, (1.544, 55.9)),  # 10
    (5.453, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 4.233, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.75216, -5.6388e-04, -8.7061e-04, -4.1063e-05, 1.7746e-05, -1.6361e-05, 0.0),
    3: (-1.5318, 3.5825e-02, -2.3164e-02, 6.8588e-03, -1.4079e-03, 1.5797e-04, 0.0),
    4: (-7.7246, 5.541e-02, -3.8295e-02, 1.353e-02, -2.8451e-03, 3.1215e-04, 0.0),
    5: (-99.0, 9.2546e-02, -2.3575e-02, -2.028e-02, 1.2971e-02, -2.975e-03, 3.2115e-04),
    6: (27.03, -1.8601e-02, 3.2093e-02, -2.6895e-02, 3.2294e-03, 1.9362e-03, -3.7463e-04),
    7: (-3.5899, 2.5917e-02, 5.8681e-03, -2.0723e-02, 1.0425e-02, -2.233e-03, 2.0654e-04),
    8: (-5.1682, 6.7838e-02, -4.9099e-02, 1.225e-02, -1.3325e-03, 1.5795e-04, 0.0),
    9: (-1.5545, -4.6324e-02, -6.0584e-03, 1.2653e-02, -7.1867e-03, 1.7733e-03, -4.0985e-06),
    10: (-19.541, -5.1589e-02, -1.1974e-02, 7.5396e-03, -3.5774e-03, 9.0815e-04, 0.0),
    11: (4.3337, -6.2643e-02, 4.3553e-03, -7.8621e-04, 4.4819e-04, -8.8343e-05, 0.0),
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
