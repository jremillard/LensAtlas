"""US9277152B2/embodiment-2: miniature camera lens, 6 elements, 3.64 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.64 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.154, None),  # 1: stop
    (1.679, 0.382, (1.544, 55.9)),
    (2.351, 0.1, None),
    (1.398, 0.315, (1.535, 56.3)),
    (2.175, 0.162, None),  # 5
    (71.941, 0.42, (1.65, 21.4)),
    (6.172, 0.19, None),
    (-16.731, 0.45, (1.544, 55.9)),
    (-5.452, 0.193, None),
    (8.642, 0.37, (1.65, 21.4)),  # 10
    (4.773, 0.08, None),
    (1.522, 0.85, (1.535, 55.7)),
    (1.47, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.417, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.3127, 7.7734e-02, 1.1522e-01, -4.2904e-01, 5.8643e-01, -3.7763e-01, 0.0, 0.0),
    3: (-2.4558, -4.4154e-01, 9.7073e-01, -1.8526e+00, 1.9209e+00, -9.325e-01, 0.0, 0.0),
    4: (-0.39804, -5.352e-01, 8.4141e-01, -1.5462e+00, 1.6787e+00, -1.143e+00, 2.478e-01, 0.0),
    5: (3.7878, -3.5049e-01, 2.4653e-02, 2.4712e-01, -6.6838e-01, 6.4653e-01, -3.7405e-01, 0.0),
    6: (-10.0, -2.4532e-01, 6.6853e-02, 2.4738e-01, -2.6253e-02, -2.5275e-01, 1.0849e-01, 0.0),
    7: (-5.7183, -7.4148e-02, 3.0583e-02, 1.6008e-01, -1.5764e-01, 1.7027e-02, 3.6604e-02, 0.0),
    8: (-6.0242, 7.0416e-02, -4.9288e-02, 3.4818e-01, -7.3926e-01, 6.2677e-01, -2.0686e-01, 0.0),
    9: (-10.0, -9.1463e-02, 2.6569e-01, -2.2559e-01, 1.1234e-01, -3.5837e-02, 3.9177e-03, 0.0),
    10: (3.0, 9.8474e-02, -2.2231e-01, 1.4789e-01, -4.7498e-02, -7.5694e-03, 5.6766e-03, 0.0),
    11: (0.0028707, 1.2371e-01, -3.1324e-01, 2.918e-01, -1.7031e-01, 6.0277e-02, -1.19e-02, 1.0287e-03),
    12: (-3.2016, -1.6628e-01, 3.1719e-02, 1.7894e-02, -1.0407e-02, 2.2078e-03, -2.1159e-04, 7.0698e-06),
    13: (-1.0167, -2.1281e-01, 9.9882e-02, -4.2247e-02, 1.2918e-02, -2.432e-03, 2.4738e-04, -1.0381e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
