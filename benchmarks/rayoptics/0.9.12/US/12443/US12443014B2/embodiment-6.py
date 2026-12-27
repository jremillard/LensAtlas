"""US12443014B2/embodiment-6: camera lens, 5 elements, 13.05 mm, f/3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 13.05 / 3.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.303, None),  # 1
    (7.5113, 1.073, (1.587, 28.3)),
    (-5.6018, 0.197, None),
    (-90.3042, 0.426, (1.587, 28.3)),
    (2.641, 0.502, None),  # 5
    (0.0, -0.165, None),  # 6: stop
    (4.4395, 0.947, (1.544, 56)),
    (33.3097, 0.537, None),
    (-1.9652, 0.997, (1.544, 56)),
    (-1.8284, 0.035, None),  # 10
    (15.2807, 0.304, (1.669, 19.5)),
    (7.2373, -0.2, None),
    (0.0, 0.5, None),
    (0.0, 15.5, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.039, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (7.4813, 1.00441e-03, 1.769e-03, -2.52732e-04, 2.8674e-05, 1.42675e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-41.2221, 6.49441e-03, 7.32355e-04, -3.09922e-04, 3.20241e-04, -1.12684e-04, 1.04734e-05, 0.0, 0.0, 0.0),
    4: (-68.6219, 3.27444e-02, -4.83839e-02, 2.74934e-02, -7.63317e-03, 8.72115e-04, -2.29045e-05, 0.0, 0.0, 0.0),
    5: (-0.807657, 3.03109e-02, -4.78746e-02, -4.47381e-03, 4.12409e-02, -3.6609e-02, 1.85742e-02, -5.91105e-03, 1.07051e-03, -8.27559e-05),
    7: (2.25701, 2.01165e-02, -1.43744e-02, -1.20297e-02, 1.22792e-02, -3.63876e-03, 3.45065e-04, 0.0, 0.0, 0.0),
    8: (-90.0, -3.95789e-03, 1.12269e-02, -1.29729e-02, 5.83698e-03, -1.26239e-03, 1.0235e-04, 0.0, 0.0, 0.0),
    9: (-3.95251, -9.08208e-03, 1.68084e-02, -1.33763e-02, 7.17063e-03, -2.14846e-03, 3.74164e-04, -2.88393e-05, 0.0, 0.0),
    10: (-3.27796, -1.61803e-02, -1.56382e-03, 4.42596e-03, -2.32381e-03, 9.54602e-04, -2.34117e-04, 2.44355e-05, 0.0, 0.0),
    11: (-33.2808, -9.68814e-02, 3.09843e-02, -8.57914e-03, 4.68117e-03, -1.81464e-03, 3.26825e-04, -2.1514e-05, 0.0, 0.0),
    12: (-90.0, -8.66105e-02, 3.60767e-02, -1.29167e-02, 4.84398e-03, -1.33244e-03, 1.99766e-04, -1.19507e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
