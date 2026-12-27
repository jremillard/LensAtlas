"""US8675289B2/embodiment-5: miniature camera lens, 5 elements, 3.01 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.01 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.64443, 0.404, (1.544, 55.9)),  # 1
    (13.1204, 0.024, None),
    (0.0, 0.204, None),  # 3: stop
    (5.535, 0.296, (1.634, 23.8)),
    (1.62881, 0.093, None),  # 5
    (4.6984, 0.571, (1.544, 55.9)),
    (-1.50333, 0.354, None),
    (-0.69288, 0.317, (1.583, 30.2)),
    (-0.74657, 0.03, None),
    (2.72391, 0.668, (1.535, 56.3)),  # 10
    (0.97191, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.653179, -1.78939e-02, 1.80327e-01, -8.62223e-01, 1.73901e+00, -1.68947e+00, 8.21145e-02, 0.0),
    2: (-1.0, -1.30082e-01, 3.93518e-02, -2.17746e-01, 4.34472e-01, -1.06898e+00, -1.29541e-01, 0.0),
    4: (-6.56052, -5.14353e-01, 5.92991e-01, -1.54483e+00, 1.91358e+00, -1.21658e+00, 7.48571e-02, 0.0),
    5: (-10.6334, -2.48468e-01, 3.37723e-01, -4.22465e-01, -3.9019e-02, -5.20678e-04, 5.49388e-02, 0.0),
    6: (3.0, -1.70239e-01, 1.31243e-01, 5.44505e-01, -5.4884e-01, -1.51302e+00, 2.97235e+00, -1.60448e+00),
    7: (1.42357, -2.18114e-02, 6.15018e-02, 5.8983e-02, 6.02992e-01, -4.78116e-01, 5.13445e-02, 0.0),
    8: (-1.92755, 1.60959e-01, -8.50533e-01, 1.40544e+00, -1.07686e+00, 1.07551e-01, 3.70607e-01, -2.8515e-01),
    9: (-0.728079, 4.71774e-01, -4.20002e-01, 1.34882e-01, 2.06944e-01, -1.19327e-01, -1.32807e-01, 1.14029e-01),
    10: (-30.0, -2.55979e-01, 5.36606e-02, -3.94013e-02, 5.81383e-03, -2.7375e-03, -1.67054e-03, 4.46742e-03),
    11: (-6.93689, -1.1765e-01, 5.36309e-02, -2.5391e-02, 6.67641e-03, -1.01385e-03, 7.49944e-05, 0.0),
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
