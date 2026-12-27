"""US9176300B2/embodiment-4: wide-angle lens, 6 elements, 2.21 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.21 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.687, 0.5, (1.544, 55.9)),  # 1
    (2.071, 2.642, None),
    (-4.328, 2.007, (1.64, 23.3)),
    (-3.538, 0.05, None),
    (0.0, 0.412, None),  # 5: stop
    (5.502, 1.367, (1.544, 55.9)),
    (-2.61, 0.636, None),
    (-6.01, 0.5, (1.847, 23.8)),
    (2.857, 0.005, None),
    (2.857, 2.008, (1.804, 46.5)),  # 10
    (-4.93, 0.183, None),
    (4.147, 0.4, (1.64, 23.3)),
    (2.618, 0.891, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.819, 7.5808e-04, -1.7015e-05, -2.9863e-07, 8.0532e-08, 0.0, 0.0),
    2: (-0.6027, 4.5143e-03, -2.4722e-04, 3.6553e-04, -5.1778e-05, 0.0, 0.0),
    3: (1.7216, -7.9103e-03, 4.2553e-04, 6.0294e-04, -2.3619e-05, 0.0, 0.0),
    4: (-4.433, 2.0262e-03, 1.5884e-03, 1.4384e-04, 4.1808e-04, 0.0, 0.0),
    6: (1.4407, 5.8179e-03, -3.0328e-03, 5.5116e-04, -3.0947e-05, 0.0, 0.0),
    7: (0.016121, 1.9017e-03, 9.4215e-04, -1.4296e-04, 6.0066e-05, 0.0, 0.0),
    12: (-18.294, -4.0077e-02, -7.8735e-03, 5.1277e-03, -1.5704e-03, 2.6745e-04, -1.7561e-05),
    13: (-1.7916, -6.119e-02, 8.0938e-03, 9.4435e-04, -5.7626e-04, 1.1174e-04, -7.4617e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
