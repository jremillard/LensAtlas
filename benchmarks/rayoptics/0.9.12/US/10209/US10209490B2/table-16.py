"""US10209490B2/table-16: miniature camera lens, 6 elements, 5.23 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.23 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.133, None),  # 1: stop
    (2.127, 0.74, (1.543, 56.5)),
    (-4.513, 0.05, None),
    (-33.1, 0.337, (1.607, 26.6)),
    (3.003, 0.669, None),  # 5
    (-2.741, 0.55, (1.583, 30.2)),
    (-1.895, 0.177, None),
    (-1.947, 0.644, (1.543, 56.5)),
    (-1.338, 0.088, None),
    (2.412, 0.348, (1.633, 23.4)),  # 10
    (1.245, 0.717, None),
    (-21.655, 0.842, (1.633, 23.4)),
    (4.869, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.223, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.52002, -2.2882e-03, -2.0336e-02, 1.7468e-02, -3.7433e-02, 0.0, 0.0, 0.0),
    3: (-41.757, -4.3478e-02, -3.3478e-02, 1.0946e-02, -2.1546e-02, -2.3437e-03, 0.0, 0.0),
    4: (9.6483, 4.1633e-03, -2.9133e-02, 1.4544e-02, -1.4235e-03, -9.5429e-04, 0.0, 0.0),
    5: (-12.96, 5.1902e-02, 3.9326e-04, 3.3018e-03, 6.1496e-03, -1.5001e-03, 0.0, 0.0),
    6: (-4.3835, -6.7165e-02, -8.4176e-03, 1.1048e-03, 7.3904e-04, 2.6753e-04, 0.0, 0.0),
    7: (0.8873, -5.3495e-03, 3.5726e-04, 2.1546e-03, 1.498e-03, 0.0, 0.0, 0.0),
    8: (0.82627, -7.7651e-04, 1.3896e-03, 1.0569e-03, 9.9043e-04, 0.0, 0.0, 0.0),
    9: (-2.409, -2.4408e-02, -1.9213e-03, -1.6501e-04, 4.4558e-04, 4.1869e-05, 0.0, 0.0),
    10: (-12.287, -5.2986e-02, 3.049e-03, 2.8577e-04, -6.2786e-05, 1.5022e-05, -1.1361e-08, -1.0225e-08),
    11: (-4.0951, -3.639e-02, 6.1154e-03, -5.2203e-04, 1.1444e-05, 1.3273e-06, 3.1565e-09, -5.2233e-10),
    12: (-1.0, 5.4006e-03, 1.8569e-04, -5.4768e-05, 2.4222e-07, 2.7118e-09, -2.643e-09, 2.8453e-11),
    13: (-75.574, -2.4892e-02, 2.8463e-03, -1.9231e-05, -1.2751e-05, 1.454e-07, 8.2132e-09, 6.0409e-11),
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
