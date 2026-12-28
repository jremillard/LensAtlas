"""US8804253B2/embodiment-1: miniature camera lens, 5 elements, 3.74 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.74 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.69721, 0.427, (1.544, 55.9)),  # 1
    (29.8507, -0.027, None),
    (0.0, 0.077, None),  # 3: stop
    (-16.7304, 0.265, (1.65, 21.4)),
    (10.8166, 0.1, None),  # 5
    (1.55973, 0.265, (1.65, 21.4)),
    (1.36486, 0.546, None),
    (11.9332, 0.488, (1.544, 55.9)),
    (-15.753, 0.526, None),
    (2.2119, 0.676, (1.544, 55.9)),  # 10
    (1.48152, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.1457, -6.61851e-03, -5.45783e-02, -4.04862e-01, 2.94448e-01, 5.73447e-02, -4.92705e-02),
    2: (-1.0, -3.92179e-01, 1.4463e-01, 9.36894e-01, -2.05906e+00, 1.3167e+00, -5.97188e-06),
    4: (10.0, 8.60813e-03, 1.93965e-01, 6.53166e-01, -1.37878e+00, 9.18112e-01, 0.0),
    5: (-15.0, 2.72277e-01, -2.95912e-02, 9.64733e-02, -5.50176e-01, 6.92881e-01, 0.0),
    6: (-1.0, -1.26486e-01, 1.19529e-01, -1.86002e-01, 2.23857e-01, -1.24657e-01, 0.0),
    7: (-4.10763, -4.7974e-03, 6.03694e-02, -7.42948e-02, 2.62041e-02, 1.00314e-01, -8.72652e-02),
    8: (-1.0, -4.57619e-02, 2.76086e-02, -5.89656e-02, 6.81831e-02, -4.82024e-02, 1.29402e-02),
    9: (-10.0, -1.08622e-01, 6.86049e-02, -2.23214e-02, 6.67286e-03, -1.06593e-03, -3.30396e-04),
    10: (-1.0, -2.33623e-01, 1.37223e-02, 2.0247e-02, -3.69545e-03, -1.19496e-04, 3.04632e-05),
    11: (-1.0, -1.96785e-01, 5.8174e-02, -1.68741e-02, 3.35068e-03, -4.00203e-04, 2.1957e-05),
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
