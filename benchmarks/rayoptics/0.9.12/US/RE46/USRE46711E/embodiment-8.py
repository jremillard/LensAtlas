"""USRE46711E/embodiment-8: miniature camera lens, 7 elements, 5.08 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.08 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.10605, 0.727, (1.53, 55.8)),  # 1
    (16.3773, 0.058, None),
    (0.0, 0.042, None),  # 3: stop
    (9.3964, 0.24, (1.65, 21.4)),
    (4.1712, 0.447, None),  # 5
    (-6.9047, 0.449, (1.53, 55.8)),
    (-3.7456, 0.05, None),
    (-237.5317, 0.364, (1.53, 55.8)),
    (-91.2717, 0.476, None),
    (-1.26493, 0.3, (1.65, 21.4)),  # 10
    (-1.6877, 0.09, None),
    (4.7165, 0.612, (1.53, 55.8)),
    (-4.604, 0.936, None),
    (-4.0914, 0.46, (1.53, 55.8)),
    (3.7208, 0.5, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.294, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.890178, -4.95272e-03, -1.44552e-02, 2.49942e-02, -2.93336e-02, 1.61703e-02, -4.07081e-03),
    2: (-0.361096, -4.57358e-02, 5.2977e-02, -3.15473e-02, 2.41746e-03, 4.3975e-03, -1.46693e-03),
    4: (-38.3218, -9.83371e-02, 1.11966e-01, -6.3164e-02, 7.64209e-03, 1.24249e-02, -4.15965e-03),
    5: (-9.14738, -5.31829e-02, 6.97942e-02, -3.75623e-02, 1.03095e-02, 5.48284e-04, 1.09866e-03),
    6: (-19.8164, -3.94999e-02, -1.95451e-02, 3.72584e-04, -8.46446e-03, 2.58665e-03, -1.17926e-08),
    7: (-2.56555, -6.18956e-02, 1.87497e-02, -1.53337e-02, 2.17052e-03, 1.95878e-03, -4.05129e-04),
    8: (3.0, -1.04186e-01, 4.15342e-03, 8.38758e-03, 8.77193e-04, -4.85466e-04, 1.22623e-05),
    9: (-1.03183, -5.10015e-02, -2.98507e-02, 9.54388e-03, 1.30623e-03, -4.86555e-04, 8.10409e-06),
    10: (-1.76852, 1.5555e-01, -1.66325e-01, 9.12039e-02, -4.24285e-02, 1.37199e-02, -1.81567e-03),
    11: (-3.42595, 3.32805e-02, -5.00058e-02, 2.7015e-02, -1.14852e-02, 2.89303e-03, -2.38389e-04),
    12: (-6.58821, -6.25392e-02, 2.57139e-02, -7.55747e-03, 9.90623e-04, -1.45805e-04, 1.3085e-05),
    13: (-16.1451, -8.1441e-03, -7.65552e-03, 9.57982e-03, -3.64717e-03, 5.80279e-04, -3.36611e-05),
    14: (-2.62115, -4.42315e-02, 7.71517e-03, -2.57484e-04, -1.43974e-05, 7.50606e-07, -2.4654e-08),
    15: (-21.1643, -2.19259e-02, 3.60828e-03, -5.48595e-04, 5.09581e-05, -3.19315e-06, 1.00041e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
