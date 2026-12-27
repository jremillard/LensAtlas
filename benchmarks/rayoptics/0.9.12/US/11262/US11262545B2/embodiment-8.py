"""US11262545B2/embodiment-8: camera lens, 6 elements, 12.15 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.15 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.596, None),  # 1
    (3.76, 2.1, (1.544, 56)),
    (48.848, 0.048, None),
    (7.956, 0.369, (1.583, 30.2)),
    (2.424, 0.108, None),  # 5
    (4.016, 0.614, (1.544, 56)),
    (-15.21, 0.013, None),
    (0.0, 0.082, None),  # 8: stop
    (26.794, 1.322, (1.583, 30.2)),
    (2.581, 0.262, None),  # 10
    (19.485, 0.992, (1.679, 18.4)),
    (-32.755, 0.088, None),
    (3.029, 0.483, (1.614, 26)),
    (3.526, 0.64, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 4.885, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.67045, -2.0116e-03, -2.6437e-04, 1.7736e-06, 6.112e-07, -4.3992e-07, 0.0, 0.0),
    3: (-46.794, 4.8645e-03, -2.8038e-03, 1.4225e-03, -4.2238e-04, 4.5741e-05, 0.0, 0.0),
    4: (16.203, -3.7739e-02, 1.8587e-02, -7.8671e-03, 1.6082e-03, -1.6515e-04, 0.0, 0.0),
    5: (0.68345, -6.308e-02, 2.7788e-02, -1.4023e-02, 2.9802e-03, -3.8785e-04, 0.0, 0.0),
    6: (0.0, 4.5174e-03, -2.5431e-03, -8.5223e-05, -5.281e-05, -3.3864e-05, 0.0, 0.0),
    7: (0.0, 8.418e-04, -2.2821e-03, -2.3898e-04, 1.9337e-04, -2.6851e-05, 0.0, 0.0),
    9: (-1.0, -3.2464e-02, 9.6011e-03, -1.2627e-03, -4.0352e-04, 1.3091e-04, 0.0, 0.0),
    10: (-2.7997, 1.203e-02, -1.7327e-02, 1.8368e-02, -7.0646e-03, 1.0913e-03, 0.0, 0.0),
    11: (90.0, 7.1369e-02, -5.4481e-02, 3.6285e-02, -1.3872e-02, 2.4425e-03, -1.3971e-04, 0.0),
    12: (-1.0, 4.906e-02, -5.7686e-02, 5.9017e-02, -2.7621e-02, 5.5049e-03, -3.3622e-04, 0.0),
    13: (-13.874, -1.2494e-02, -6.7359e-02, 6.852e-02, -3.0146e-02, 5.2959e-03, -1.187e-04, -2.5616e-05),
    14: (-19.692, -3.286e-02, -1.6663e-02, 1.4395e-02, -2.912e-03, -1.7909e-03, 9.4766e-04, -1.2836e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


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
