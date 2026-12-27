"""US12321037B2/embodiment-3: wide-angle lens, 5 elements, 0.98 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.98 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.0, 1.3, (1.773, 49.62)),  # 1
    (3.348, 2.589, None),
    (-8.92, 0.7, (1.545, 56)),
    (2.611, 1.163, None),
    (-15.961, 2.5, (1.661, 20.37)),  # 5
    (-3.36, 2.101, None),
    (0.0, 0.705, None),  # 7: stop
    (2.678, 1.728, (1.545, 56)),
    (-1.682, 0.124, None),
    (-1.529, 0.772, (1.661, 20.37)),  # 10
    (-2.472, 0.4, None),
    (0.0, 0.4, (1.523, 55)),
    (0.0, 1.0, None),
    (0.0, 0.4, (1.523, 55)),
    (0.0, 0.221, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.61e-05, 7.85e-05, 0.0, 0.0),
    4: (0.0, -2.89e-02, 1.26e-05, 0.0, 0.0),
    5: (0.0, -1.36e-02, -1.49e-03, 5.34e-04, -3.21e-05),
    6: (-0.697, 1.86e-03, -2.36e-04, 6.63e-05, -6.01e-06),
    8: (0.0, 1.31e-03, 2.39e-03, 0.0, 0.0),
    9: (0.0, 5.55e-02, 0.0, 0.0, 0.0),
    10: (0.0, 5.76e-02, 9.31e-03, 1.87e-03, -1.07e-03),
    11: (0.0, 3.87e-02, 6.85e-04, 6.28e-03, -1.46e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
