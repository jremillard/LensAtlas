"""US8743478B2/table-1: miniature camera lens, 5 elements, 4.3 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.3 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.54334, 0.565, (1.544, 55.9)),  # 1
    (-50.0205, -0.006, None),
    (0.0, 0.149, None),  # 3: stop
    (-28.9687, 0.25, (1.634, 23.8)),
    (3.6968, 0.526, None),  # 5
    (-1.99721, 0.374, (1.634, 23.8)),
    (-2.61127, 0.144, None),
    (7.0822, 0.433, (1.544, 55.9)),
    (-28.9855, 0.659, None),
    (1.31851, 0.406, (1.544, 55.9)),  # 10
    (1.05266, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.512, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.306355, 2.50446e-03, -1.55993e-02, 1.52702e-02, -4.34215e-02, 0.0, 0.0),
    2: (-30.0, -4.942e-02, 2.4778e-02, -2.25423e-02, -2.73589e-02, 2.53422e-02, 0.0),
    4: (-20.0, -6.1449e-03, 9.23046e-02, -1.89711e-02, -6.14602e-03, 3.76475e-02, 0.0),
    5: (2.88304, 4.9973e-02, 4.34781e-02, 9.45095e-02, -1.6287e-01, 1.56936e-01, 0.0),
    6: (0.0427633, -7.6747e-02, 2.50419e-02, -3.96334e-02, 3.46322e-02, -2.39569e-02, 0.0),
    7: (2.87761, -8.66151e-02, 6.7296e-02, -1.73962e-02, 1.33287e-02, 1.68817e-03, 0.0),
    8: (-20.0, -5.089e-02, 8.88439e-03, -4.10142e-04, -6.15772e-04, 2.04068e-04, 0.0),
    9: (-20.0, -1.28834e-02, -3.94794e-03, 8.50755e-04, 8.77634e-05, -6.24845e-05, 0.0),
    10: (-6.29779, -7.52268e-02, 8.16349e-03, 3.31543e-04, -6.50499e-05, 0.0, 0.0),
    11: (-4.56785, -5.78631e-02, 1.00587e-02, -1.68186e-03, 3.97827e-05, 2.08062e-05, -1.24326e-06),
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
