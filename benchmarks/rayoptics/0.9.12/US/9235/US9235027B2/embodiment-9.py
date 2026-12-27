"""US9235027B2/embodiment-9: miniature camera lens, 6 elements, 3.75 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.75 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.29, None),  # 1: stop
    (1.534, 0.565, (1.544, 55.9)),
    (9.051, 0.124, None),
    (7.127, 0.25, (1.64, 23.3)),
    (2.447, 0.277, None),  # 5
    (10.259, 0.379, (1.544, 55.9)),
    (-3.646, 0.373, None),
    (-0.866, 0.335, (1.64, 23.3)),
    (-1.383, 0.04, None),
    (1.485, 0.495, (1.544, 55.9)),  # 10
    (6.937, 0.435, None),
    (-3.041, 0.35, (1.535, 55.7)),
    (5.461, 0.3, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.483, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.097181, 1.2723e-02, -6.5319e-02, 3.4532e-01, -8.3382e-01, 9.9958e-01, -5.1237e-01, 3.4762e-02),
    3: (13.676, -7.7467e-02, -4.2461e-02, 8.125e-01, -2.778e+00, 4.6506e+00, -4.1228e+00, 1.4459e+00),
    4: (-65.094, -1.9406e-01, 9.2884e-02, 1.1495e+00, -4.4863e+00, 8.0014e+00, -7.4642e+00, 2.806e+00),
    5: (-9.9561, -8.6036e-02, 2.0326e-01, -5.8608e-02, -1.1629e-01, 1.2346e-01, -7.0618e-02, 4.6475e-02),
    6: (-37.434, -9.9193e-02, 1.3634e-01, -7.9424e-01, 2.1258e+00, -3.2989e+00, 2.7911e+00, -9.1387e-01),
    7: (5.6319, 3.7936e-03, -9.362e-03, -1.6839e-01, 4.3257e-01, -5.2821e-01, 3.1015e-01, -3.6032e-02),
    8: (-4.3577, -8.6706e-02, 1.1091e-01, -1.167e-01, 3.5863e-01, -4.9817e-01, 3.0172e-01, -6.945e-02),
    9: (-0.63966, -1.3442e-03, 3.7675e-02, 5.8662e-02, -4.1188e-02, 1.0262e-02, -1.4022e-03, 0.0),
    10: (-13.483, 4.2093e-02, -2.7921e-01, 3.2127e-01, -2.017e-01, 6.0801e-02, -6.8368e-03, 1.5676e-05),
    11: (-5.1989, 9.7916e-02, -3.4097e-01, 3.4649e-01, -1.9913e-01, 6.5479e-02, -1.1346e-02, 7.9832e-04),
    12: (0.10427, -1.1151e-01, 2.5821e-02, 2.9371e-02, -1.6265e-02, 3.4352e-03, -3.3103e-04, 1.1843e-05),
    13: (1.1352, -1.9302e-01, 1.2839e-01, -5.9264e-02, 1.8014e-02, -3.4922e-03, 3.8291e-04, -1.7595e-05),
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
