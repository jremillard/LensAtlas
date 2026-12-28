"""US9176300B2/embodiment-3: wide-angle lens, 6 elements, 1.9 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.9 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.697, 0.5, (1.53, 55.8)),  # 1
    (1.494, 1.951, None),
    (-4.914, 3.158, (1.583, 30.2)),
    (-4.435, 0.34, None),
    (0.0, -0.24, None),  # 5: stop
    (2.181, 1.769, (1.53, 55.8)),
    (-4.448, 0.439, None),
    (-3.562, 0.5, (1.66, 22)),
    (3.267, 0.05, None),
    (2.773, 2.216, (1.53, 55.8)),  # 10
    (-2.328, 0.1, None),
    (-7.243, 0.4, (1.66, 22)),
    (46.413, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.017, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (4.8781, 6.5268e-04, -9.5817e-06, -9.9844e-07, 2.8652e-07, 0.0, 0.0),
    2: (-0.84204, 6.8057e-03, 3.0941e-03, 1.1138e-04, -1.3744e-04, 0.0, 0.0),
    3: (4.7983, -7.9962e-03, -2.0039e-04, 1.8269e-04, 1.5542e-04, 0.0, 0.0),
    4: (1.5284, 5.5925e-03, 2.7696e-03, 2.3192e-04, -1.0052e-04, 0.0, 0.0),
    6: (0.34265, -1.555e-04, 1.8305e-03, -5.9627e-04, -1.7261e-03, 0.0, 0.0),
    7: (9.4372, -1.9412e-02, -1.5605e-05, 2.3953e-04, -8.1178e-04, 0.0, 0.0),
    8: (3.8198, -9.8789e-02, -2.7735e-02, 1.2696e-02, -1.5143e-02, 0.0, 0.0),
    9: (-17.042, -3.5401e-03, -8.7511e-03, 6.4451e-03, -1.6659e-03, 0.0, 0.0),
    10: (-8.9283, 2.9223e-02, -3.0702e-03, 4.8172e-04, -2.0118e-05, 0.0, 0.0),
    11: (0.059418, 1.5884e-02, -3.2916e-03, 1.0311e-03, 8.4316e-05, 0.0, 0.0),
    12: (5.7529, -4.3836e-02, -4.0971e-03, 5.2458e-04, -4.7541e-04, 2.6745e-04, -1.7561e-05),
    13: (-90.0, -4.3496e-02, 2.2665e-03, 1.2079e-03, -3.1196e-04, 1.1174e-04, -7.4617e-06),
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
