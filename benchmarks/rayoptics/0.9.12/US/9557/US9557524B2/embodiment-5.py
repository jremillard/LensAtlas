"""US9557524B2/embodiment-5: miniature camera lens, 5 elements, 6.1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.1 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.46855, 0.472, (1.64, 23.3)),  # 1
    (1.99223, 0.418, None),
    (0.0, 0.278, None),  # 3: stop
    (-29.6736, 1.019, (1.544, 55.9)),
    (-2.47219, 1.512, None),  # 5
    (-2.97325, 1.022, (1.535, 56.3)),
    (-2.16031, 0.464, None),
    (-0.84784, 0.861, (1.64, 23.3)),
    (-1.85707, 0.05, None),
    (2.30071, 1.756, (1.544, 55.9)),  # 10
    (19.2308, 1.6, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 1.618, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.34034, -4.54095e-04, -1.57521e-03, 1.45892e-03, 2.91486e-04, 0.0, 0.0),
    2: (1.91141, -1.63063e-02, -2.41103e-02, 1.91901e-02, -1.26194e-02, 0.0, 0.0),
    4: (1.0, -2.06813e-02, -1.15274e-02, 5.05576e-03, 4.26e-03, -1.10194e-04, 0.0),
    5: (0.533045, -1.67467e-02, -4.02034e-03, 9.51642e-04, 2.71012e-04, -1.15724e-03, 5.63132e-04),
    6: (0.974708, -1.0197e-02, 7.96391e-04, 7.87207e-05, 2.10532e-04, 0.0, 0.0),
    7: (-0.148833, -8.76874e-03, -1.23942e-03, 3.3659e-04, 3.24348e-05, 0.0, 0.0),
    8: (-2.0055, -4.22901e-02, 1.017e-02, -8.12018e-04, 0.0, 0.0, 0.0),
    9: (-1.04254, 1.3204e-02, -1.05327e-03, 2.03459e-04, 5.1621e-06, -4.31884e-06, 2.82594e-07),
    10: (-7.02968, -1.56014e-03, 3.08552e-04, -1.74111e-04, 1.9507e-05, -8.70757e-07, 0.0),
    11: (-17.0025, -1.23902e-03, -2.78032e-04, -4.18139e-05, 5.8525e-06, -2.48019e-07, 0.0),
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
