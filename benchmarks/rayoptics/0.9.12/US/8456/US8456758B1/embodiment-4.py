"""US8456758B1/embodiment-4: miniature camera lens, 5 elements, 3.89 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.89 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.46155, 0.541, (1.544, 55.9)),  # 1
    (3.608, 0.079, None),
    (0.0, 0.02, None),  # 3: stop
    (8.9056, 0.314, (1.634, 23.8)),
    (2.79889, 0.195, None),  # 5
    (4.7135, 0.492, (1.544, 55.9)),
    (-3.6632, 0.624, None),
    (-1.10483, 0.36, (1.634, 23.8)),
    (-1.3475, 0.123, None),
    (2.08008, 0.7, (1.544, 55.9)),  # 10
    (1.27111, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.214944, -1.41695e-02, 5.94592e-02, -2.06559e-01, 2.65459e-01, -1.73009e-01, -3.62292e-03, 0.0),
    2: (14.3813, -1.97189e-01, 9.98624e-02, -9.66015e-02, -1.1292e-01, -3.51899e-02, 6.93643e-03, 0.0),
    4: (-84.4882, -2.37809e-01, 4.75319e-01, -3.85618e-01, 5.91359e-02, 1.70813e-02, -7.61153e-03, 0.0),
    5: (-12.0099, -1.24569e-01, 4.07448e-01, -1.8382e-01, 1.41802e-02, 1.5453e-02, -4.03665e-02, 0.0),
    6: (-20.3037, -1.31422e-01, 7.81618e-03, 1.55346e-01, 1.91765e-02, -2.79591e-01, 3.41477e-01, -1.62513e-01),
    7: (-17.8786, -9.34072e-02, -8.80933e-02, 1.39578e-01, -1.20164e-02, -2.13617e-02, -2.56032e-03, 0.0),
    8: (-3.46677, 4.72951e-02, -4.34127e-01, 4.51366e-01, -1.47457e-01, 1.4769e-02, -1.38318e-02, -2.96287e-03),
    9: (-0.352703, 1.27249e-01, -1.38734e-01, 3.73655e-02, 5.56825e-02, -9.97086e-03, -2.06141e-02, 6.87663e-03),
    10: (-15.6169, -1.66653e-01, 5.05339e-02, -1.18038e-02, 1.93497e-03, 5.48904e-04, -1.83349e-04, 8.45456e-06),
    11: (-6.29881, -7.49457e-02, 2.75418e-02, -8.23131e-03, 1.57091e-03, -1.73186e-04, 9.19346e-06, 0.0),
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
