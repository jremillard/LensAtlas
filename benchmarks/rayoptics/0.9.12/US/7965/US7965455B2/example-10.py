"""US7965455B2/example-10: miniature camera lens, 4 elements, 5.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.03, None),  # 1: stop
    (2.58, 0.732, (1.553, 71.7)),
    (-14.655, 0.336, None),
    (-344.136, 0.5, (1.632, 23)),
    (6.157, 0.7, None),  # 5
    (-2.573, 1.068, (1.53, 55.8)),
    (-1.281, 0.1, None),
    (5.433, 0.85, (1.53, 55.8)),
    (1.351, 0.85, None),
    (0.0, 0.145, (1.518, 64.1)),  # 10
    (0.0, 0.939, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.15, 6.062e-02, -6.006e-02, 2.032e-02, -8.936e-03, 0.0, 0.0, 0.0),
    3: (9.485, -4.818e-02, -8.611e-03, -3.694e-03, -2.25e-03, 0.0, 0.0, 0.0),
    4: (0.0, -2.163e-02, -9.582e-04, 1.788e-02, -4.822e-03, 0.0, 0.0, 0.0),
    5: (1.361, 1.382e-02, -2.489e-03, 7.942e-03, 3.891e-05, 0.0, 0.0, 0.0),
    6: (1.397, 3.563e-02, -1.458e-02, 1.167e-04, -5.727e-04, 0.0, 0.0, 0.0),
    7: (-4.117, -6.274e-02, 3.581e-02, -1.595e-02, 5.514e-03, -1.917e-03, 5.22e-04, -5.727e-05),
    8: (0.0, -5.756e-02, 1.463e-02, -3.005e-03, 3.635e-04, -1.774e-05, 0.0, 0.0),
    9: (-6.45, -3.08e-02, 5.432e-03, -8.12e-04, 5.911e-05, -1.871e-06, 0.0, 0.0),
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
