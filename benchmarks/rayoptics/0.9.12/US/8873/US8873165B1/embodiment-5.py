"""US8873165B1/embodiment-5: miniature camera lens, 5 elements, 3.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.7 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.71, 0.58, (1.544, 55.9)),  # 1: stop
    (-8.03, 0.07, None),
    (7.45, 0.25, (1.632, 23.4)),
    (1.88, 0.36, None),
    (7.95, 0.48, (1.544, 55.9)),  # 5
    (-35.0, 0.36, None),
    (-2.13, 0.53, (1.535, 55.5)),
    (-0.95, 0.15, None),
    (-50.0, 0.69, (1.515, 57.2)),
    (1.19, 0.28, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.62, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-2.25, 4.69e-02, 1.06e-02, -6.85e-02, 7.13e-02, -2.65e-02, -3.07e-02, 0.0, 0.0),
    2: (20.3, 5.36e-02, -3.69e-02, -3.36e-02, -1.97e-02, 5.37e-03, -4.9e-04, 0.0, 0.0),
    3: (2.57, -3.09e-02, 9.45e-02, -1.01e-01, -4.47e-02, 5.11e-02, 1.49e-02, 0.0, 0.0),
    4: (-7.86, 4.61e-02, 7.52e-02, -5.34e-02, -3.12e-04, 1.4e-02, 6.2e-03, 0.0, 0.0),
    5: (2.02, -8.05e-02, 2.27e-02, -3.03e-02, 5.08e-02, 1.28e-02, -1.42e-02, 0.0, 0.0),
    6: (-40.0, -5.25e-02, -8.14e-04, -2.25e-02, -1.35e-02, 2.53e-02, 1.5e-05, 0.0, 0.0),
    7: (1.95, 6.43e-02, 1.59e-02, -2.66e-02, 1.34e-03, 5.33e-03, -3.39e-03, 3.73e-03, 0.0),
    8: (-3.16, -6.98e-02, 5.79e-02, -1.34e-02, 8.55e-04, 9.27e-04, -1.19e-04, -1.25e-04, 0.0),
    9: (7.26, -7.56e-02, 3.5e-03, 6.01e-03, 1.38e-04, -1.24e-03, 3.95e-05, 1.5e-04, -2.57e-05),
    10: (-7.56, -6.3e-02, 1.98e-02, -5.72e-03, 8.41e-04, -2.32e-05, -2.24e-05, 4.72e-06, -3.34e-07),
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
