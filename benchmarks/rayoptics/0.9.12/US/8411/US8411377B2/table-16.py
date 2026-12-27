"""US8411377B2/table-16: miniature camera lens, 4 elements, 2.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.31873, 0.389, (1.535, 56.3)),  # 1
    (2.40692, 0.167, None),
    (0.0, 0.182, None),  # 3: stop
    (4.545, 0.426, (1.535, 56.3)),
    (-3.2608, 0.14, None),  # 5
    (-0.85393, 0.551, (1.53, 55.8)),
    (-0.47762, 0.07, None),
    (30.2881, 0.51, (1.65, 21.4)),
    (0.86132, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.86549, 3.66915e-01, -8.15332e-01, 4.59317e+00, -1.49817e+01, 2.42373e+01, -1.75759e+01),
    2: (19.3594, -7.19486e-02, -1.24864e-01, -7.6037e+00, 2.99935e+01, -7.04185e+01, -5.08087e+01),
    4: (-1.0, -5.08257e-01, 1.16273e+00, -1.16183e+01, 2.66815e+01, -4.29398e+00, -3.62207e+02),
    5: (-10.9993, -4.82898e-01, -2.59194e-01, 1.51794e+00, 1.63996e-01, -1.50903e+01, 1.82524e+01),
    6: (-1.94279, -8.24593e-01, 3.99188e+00, -1.63905e+01, 5.26147e+01, -7.47333e+01, 3.78742e+01),
    7: (-2.77937, -9.28037e-01, 2.27822e+00, -4.1798e+00, 3.76527e+00, -1.00123e+00, 1.20351e+00),
    8: (27.9977, 4.56602e-02, -4.90615e-01, 2.52637e-01, -1.45221e-01, -6.49306e-02, 2.11778e-03),
    9: (-9.74026, -1.20888e-01, 5.25785e-02, -7.67399e-02, 4.91384e-02, -1.53454e-02, 1.79871e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
