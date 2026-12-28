"""US7965455B2/example-3: miniature camera lens, 4 elements, 5.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.6 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (3.028, 0.908, (1.53, 55.8)),
    (-19.343, 0.408, None),
    (-105.349, 0.653, (1.649, 15)),
    (10.109, 0.9, None),  # 5
    (-3.428, 1.067, (1.53, 55.8)),
    (-1.424, 0.35, None),
    (13.691, 0.85, (1.53, 55.8)),
    (1.594, 0.75, None),
    (0.0, 0.145, (1.518, 64.1)),  # 10
    (0.0, 0.939, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.15, 3.971e-02, -2.532e-02, 8.104e-03, -2.511e-03, 0.0, 0.0, 0.0),
    3: (9.485, -2.456e-02, -6.203e-03, 4.22e-03, -1.718e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.67e-02, -4.256e-03, 9.533e-03, -1.96e-03, 0.0, 0.0, 0.0),
    5: (1.361, -3.411e-03, -1.758e-03, 2.888e-03, -3.009e-05, 0.0, 0.0, 0.0),
    6: (1.397, -9.966e-03, -5.801e-04, -8.434e-03, 2.82e-03, 0.0, 0.0, 0.0),
    7: (-4.117, -7.337e-02, 2.958e-02, -1.299e-02, 5.094e-03, -2.024e-03, 5.527e-04, -5.686e-05),
    8: (0.0, -5.366e-02, 1.56e-02, -3.106e-03, 3.671e-04, -2.013e-05, 0.0, 0.0),
    9: (-6.45, -2.777e-02, 5.456e-03, -7.957e-04, 5.992e-05, -1.974e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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
