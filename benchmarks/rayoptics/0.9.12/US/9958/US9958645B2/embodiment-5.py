"""US9958645B2/embodiment-5: miniature camera lens, 6 elements, 3.93 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.93 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.333, None),  # 1: stop
    (1.408, 0.565, (1.544, 56)),
    (5.764, 0.063, None),
    (11.786, 0.237, (1.639, 23.3)),
    (3.276, 0.247, None),  # 5
    (0.0, 0.007, None),
    (3.354, 0.269, (1.544, 56)),
    (5.612, 0.376, None),
    (-4.548, 0.3, (1.639, 23.3)),
    (-6.077, 0.158, None),  # 10
    (2.535, 0.34, (1.544, 56)),
    (2.335, 0.263, None),
    (1.92, 0.639, (1.535, 55.8)),
    (1.484, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.44753, 1.3207e-02, -2.6361e-02, 1.9958e-01, -5.2733e-01, 5.8979e-01, -2.8265e-01, 0.0),
    3: (-90.0, -2.5719e-01, 6.4774e-01, -1.0807e+00, 1.3321e+00, -1.1441e+00, 3.9983e-01, 0.0),
    4: (90.0, -4.6049e-01, 1.4696e+00, -2.6641e+00, 3.4353e+00, -2.7171e+00, 9.2684e-01, 0.0),
    5: (-13.625, -2.0153e-01, 9.0096e-01, -1.3523e+00, 1.2359e+00, -3.562e-01, -1.016e-01, 0.0),
    7: (-88.464, 5.7959e-02, -7.0493e-01, 1.9071e+00, -3.2513e+00, 3.1249e+00, -1.1766e+00, 0.0),
    8: (-62.533, -1.0986e-01, 2.639e-01, -1.2016e+00, 2.6793e+00, -3.3963e+00, 2.3631e+00, -6.4904e-01),
    9: (6.1779, -4.4549e-02, 1.9293e-01, -3.6826e-01, 3.2151e-01, -1.8628e-01, 5.2335e-02, 0.0),
    10: (-6.9501, -8.7762e-02, 6.4387e-02, 4.7749e-02, -1.5246e-01, 1.2853e-01, -4.7054e-02, 6.3649e-03),
    11: (-3.6869, -3.232e-02, -6.6263e-02, 2.9194e-02, -7.8166e-03, -3.6349e-03, 3.0049e-03, -4.7518e-04),
    12: (-23.302, 6.6027e-02, -9.1677e-02, 3.3696e-02, -5.6907e-03, -4.7754e-04, 3.2523e-04, -3.2129e-05),
    13: (-2.3504, -3.6555e-01, 2.2728e-01, -9.1453e-02, 2.4369e-02, -3.9839e-03, 3.5877e-04, -1.3613e-05),
    14: (-1.2382, -2.8559e-01, 1.5899e-01, -6.933e-02, 1.9664e-02, -3.3041e-03, 2.9711e-04, -1.0951e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
