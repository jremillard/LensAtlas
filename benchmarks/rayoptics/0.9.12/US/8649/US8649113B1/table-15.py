"""US8649113B1/table-15: miniature camera lens, 5 elements, 1.82 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.82 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.425, 0.22, (1.64, 23.3)),  # 1
    (3.111, 0.108, None),
    (0.0, -0.058, None),  # 3: stop
    (1.273, 0.425, (1.544, 55.9)),
    (-3.915, 0.27, None),  # 5
    (-1.427, 0.22, (1.64, 23.3)),
    (0.0, 0.06, None),
    (-2.654, 0.562, (1.544, 55.9)),
    (-0.558, 0.03, None),
    (1.155, 0.376, (1.535, 56.3)),  # 10
    (0.469, 0.45, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.2415, -3.8794e-02, 3.4248e-01, -1.5333e+00, 4.5717e+00, -3.8141e+00, 0.0, 0.0),
    2: (-3.7352, 9.1554e-02, -4.2385e-01, 9.7067e+00, -4.3669e+01, 9.9756e+01, 0.0, 0.0),
    4: (-2.2117, 1.4911e-01, -3.2616e-01, 1.5391e+00, -1.4863e+00, 0.0, 0.0, 0.0),
    5: (-24.921, -7.0087e-01, 4.0807e-01, -6.434e+00, 1.3714e+01, 0.0, 0.0, 0.0),
    6: (-7.9075, -2.1212e+00, 2.1723e+00, -1.9919e+01, 9.5386e+01, -1.1524e+02, 0.0, 0.0),
    7: (3.0, -8.5466e-01, 1.0275e+00, -2.2851e-01, 0.0, 0.0, 0.0, 0.0),
    8: (11.479, 3.6193e-01, -1.7654e+00, 7.6836e+00, -2.092e+01, 3.7651e+01, -3.8675e+01, 1.6961e+01),
    9: (-2.0581, -3.1121e-01, -9.0946e-02, 1.3648e+00, -1.9941e+00, 8.1631e-01, 3.7906e+00, -3.8064e+00),
    10: (-3.4524, -9.5149e-01, 1.5959e+00, -1.8369e+00, 1.496e+00, -7.8164e-01, 2.3266e-01, -3.0162e-02),
    11: (-3.268, -5.5387e-01, 9.0404e-01, -1.0319e+00, 7.6333e-01, -3.4968e-01, 8.91e-02, -9.5781e-03),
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
