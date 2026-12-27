"""US8649113B1/table-18: miniature camera lens, 5 elements, 1.92 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.92 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.501, 0.222, (1.64, 23.3)),  # 1
    (1.156, 0.104, None),
    (0.0, -0.054, None),  # 3: stop
    (0.937, 0.447, (1.542, 62.9)),
    (-5.02, 0.202, None),  # 5
    (-1.419, 0.222, (1.64, 23.3)),
    (-15.048, 0.053, None),
    (-3.658, 0.645, (1.544, 55.9)),
    (-0.539, 0.03, None),
    (1.857, 0.366, (1.535, 56.3)),  # 10
    (0.473, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.165, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.4556, 1.2126e-02, 4.0015e-01, -2.0946e+00, 3.4613e+00, -7.5684e-01, 0.0, 0.0),
    2: (-11.381, 2.949e-02, -5.7583e-01, 8.8588e+00, -4.571e+01, 9.9756e+01, 0.0, 0.0),
    4: (-6.2902, 7.4625e-02, 5.6077e-01, -3.13e+00, 3.9237e+00, 0.0, 0.0, 0.0),
    5: (2.7627, -5.9573e-01, -7.8982e-01, -2.5487e+00, 5.514e+00, 0.0, 0.0, 0.0),
    6: (-7.3732, -1.9015e+00, 2.3422e+00, -2.3528e+01, 1.0045e+02, -1.1523e+02, 0.0, 0.0),
    7: (3.0, -9.0697e-01, 9.1558e-01, -2.9475e-01, 0.0, 0.0, 0.0, 0.0),
    8: (9.4016, -7.9448e-02, -1.7171e+00, 8.1449e+00, -2.239e+01, 3.6842e+01, -3.8397e+01, 1.6931e+01),
    9: (-2.6399, -3.9853e-01, 3.7001e-03, 1.4023e+00, -2.1333e+00, 6.2356e-01, 3.7807e+00, -3.3487e+00),
    10: (-13.859, -9.1265e-01, 1.5858e+00, -1.8295e+00, 1.4891e+00, -7.8392e-01, 2.3349e-01, -3.0062e-02),
    11: (-3.988, -5.3884e-01, 8.7568e-01, -1.0188e+00, 7.5798e-01, -3.4947e-01, 8.9776e-02, -9.7537e-03),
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
