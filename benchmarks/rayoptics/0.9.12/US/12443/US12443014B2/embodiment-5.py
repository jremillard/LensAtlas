"""US12443014B2/embodiment-5: camera lens, 5 elements, 14.25 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 14.25 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.645, None),  # 1
    (5.0411, 1.241, (1.581, 40.9)),
    (-25.6673, 0.04, None),
    (14.306, 0.3, (1.562, 44.6)),
    (3.8959, 0.546, None),  # 5
    (0.0, -0.042, None),  # 6: stop
    (9.8686, 0.65, (1.544, 56)),
    (-14.5995, 0.822, None),
    (-1.2913, 0.417, (1.669, 19.5)),
    (-1.8557, 0.05, None),  # 10
    (-178.379, 0.423, (1.544, 56)),
    (-10.4857, -0.45, None),
    (0.0, 0.75, None),
    (0.0, 15.0, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.400905, -1.20817e-03, 4.92076e-04, -2.48768e-04, 5.43218e-05, -4.10875e-06, 0.0, 0.0, 0.0, 0.0),
    3: (81.5723, 1.31148e-02, -9.83153e-03, 3.83362e-03, -7.05548e-04, 5.89603e-05, -1.74653e-06, 0.0, 0.0, 0.0),
    4: (12.8799, 1.81473e-02, -2.25697e-02, 1.00015e-02, -2.16409e-03, 2.19478e-04, -8.13452e-06, 0.0, 0.0, 0.0),
    5: (-0.185422, 1.35839e-02, -1.7807e-02, 7.52383e-03, -1.63499e-03, 1.86546e-04, -3.90004e-05, 1.12026e-05, -1.49646e-06, 7.343e-08),
    7: (9.47912, 1.16287e-02, -6.07265e-03, 7.81412e-04, 1.01608e-04, -5.64111e-05, 5.18689e-06, 0.0, 0.0, 0.0),
    8: (-13.9179, 2.25854e-03, -7.98194e-04, -1.28475e-03, 6.17498e-04, -9.74195e-05, 5.82657e-06, 0.0, 0.0, 0.0),
    9: (-3.12975, -3.56091e-03, 9.67137e-03, -6.77525e-03, 2.91671e-03, -7.30269e-04, 9.73265e-05, -5.21521e-06, 0.0, 0.0),
    10: (-4.93299, -2.08634e-02, 2.3702e-02, -1.34501e-02, 5.0029e-03, -1.16029e-03, 1.51887e-04, -8.3505e-06, 0.0, 0.0),
    11: (-90.0, -8.15872e-02, 2.92082e-02, -9.29823e-03, 1.88983e-03, -1.25848e-04, -1.18284e-05, 1.61784e-06, 0.0, 0.0),
    12: (-18.6543, -4.67721e-02, 1.26135e-02, -2.70052e-03, 2.20254e-04, 8.74169e-05, -2.28606e-05, 1.55797e-06, 0.0, 0.0),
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
