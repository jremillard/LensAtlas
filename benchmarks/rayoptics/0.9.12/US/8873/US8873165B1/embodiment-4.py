"""US8873165B1/embodiment-4: miniature camera lens, 5 elements, 3.7 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.7 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.9, 0.5, (1.544, 55.9)),  # 1: stop
    (-7.41, 0.1, None),
    (6.95, 0.25, (1.632, 23.4)),
    (1.74, 0.29, None),
    (4.5, 0.49, (1.544, 55.9)),  # 5
    (-24.67, 0.49, None),
    (-2.13, 0.5, (1.535, 55.5)),
    (-0.99, 0.29, None),
    (-27.28, 0.57, (1.515, 57.2)),
    (1.26, 0.26, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.62, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-3.2, 4.04e-02, 1.59e-02, -6.61e-02, 6.56e-02, -2.71e-02, -4.97e-03, 0.0, 0.0),
    2: (-36.2, 5.58e-02, -2.51e-02, -1.37e-02, -1.06e-02, 5.12e-03, 3.52e-03, 0.0, 0.0),
    3: (14.5, -2.88e-02, 1.05e-01, -9.19e-02, -3.6e-02, 4.94e-02, -4.78e-04, 0.0, 0.0),
    4: (-7.72, 3.53e-02, 6.75e-02, -5.67e-02, -2.52e-03, 1.17e-02, 2.22e-03, 0.0, 0.0),
    5: (5.44, -8.01e-02, 1.77e-02, -3.32e-02, 4.88e-02, 1.19e-02, -1.28e-02, 0.0, 0.0),
    6: (40.0, -3.95e-02, -1.39e-02, -2.24e-02, -1.22e-02, 2.59e-02, 5.8e-04, 0.0, 0.0),
    7: (1.87, 6.37e-02, 1.99e-02, -2.27e-02, 1.94e-03, 5.01e-03, -3.65e-03, 3.29e-03, -2.54e-05),
    8: (-3.13, -6.02e-02, 6.03e-02, -1.27e-02, 9.2e-04, 9.71e-04, -1.22e-04, -1.28e-04, 0.0),
    9: (50.0, -7.5e-02, 2.82e-03, 6.34e-03, 1.19e-04, -1.24e-03, 3.84e-05, 1.49e-04, -4.5e-07),
    10: (-7.51, -6.75e-02, 2.17e-02, -6.58e-03, 1.19e-03, -8.15e-05, -2.35e-05, 6.13e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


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
