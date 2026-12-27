"""US10359607B2/embodiment-1: wide-angle lens, 5 elements, 2.76 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.76 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.516, 0.25, (1.545, 56.1)),  # 1
    (1.447, 0.386, None),
    (0.0, 0.064, None),  # 3: stop
    (4.761, 0.657, (1.534, 55.9)),
    (-2.062, -0.057, None),  # 5
    (0.0, 0.204, None),
    (4.836, 0.26, (1.669, 19.5)),
    (2.435, 0.203, None),
    (-13.329, 0.95, (1.544, 56)),
    (-1.197, 0.876, None),  # 10
    (-100.0, 0.549, (1.584, 28.2)),
    (1.506, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.291, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-18.325, 4.0763e-01, -9.9891e-02, -4.9595e-01, 1.4911e+00, -1.7249e+00, 7.7994e-01, -1.5045e-01),
    2: (-1.1128, 4.1326e-01, 2.4617e+00, -1.9664e+01, 9.2746e+01, -2.4153e+02, 3.4158e+02, -2.0368e+02),
    4: (8.7399, -1.3183e-02, 2.7592e-01, -1.6994e+00, 5.8527e+00, -1.3787e+01, 1.7698e+01, -8.6182e+00),
    5: (3.9343, -5.1371e-01, 1.3778e+00, -2.1422e+00, 1.0506e-01, 5.5258e+00, -9.2399e+00, 5.3142e+00),
    7: (-90.0, -1.006e+00, 2.1492e+00, -3.9098e+00, 7.775e+00, -1.3048e+01, 1.1933e+01, -4.1427e+00),
    8: (-15.985, -6.2484e-01, 1.0024e+00, -9.4918e-01, 1.1039e+00, -1.4286e+00, 9.7775e-01, -2.374e-01),
    9: (-3.1731, -3.7573e-02, -2.3747e-01, 5.8227e-01, -3.2817e-01, -1.0822e-01, 1.6178e-01, -4.2822e-02),
    10: (-1.6934, 1.4675e-02, -2.5161e-01, 5.8842e-01, -7.6378e-01, 5.4977e-01, -1.9247e-01, 2.5477e-02),
    11: (90.0, -1.8733e-01, -1.2473e-01, 2.9507e-01, -2.6515e-01, 1.1712e-01, -2.4478e-02, 1.9412e-03),
    12: (-0.88488, -2.7759e-01, 1.4163e-01, -5.2011e-02, 1.1781e-02, -1.586e-03, 1.1656e-04, -3.5807e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
