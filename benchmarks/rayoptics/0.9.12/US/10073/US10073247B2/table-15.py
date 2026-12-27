"""US10073247B2/table-15: wide-angle lens, 5 elements, 2.17 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.17 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.723, 1.0, (1.729, 54.7)),  # 1
    (2.318, 2.643, None),
    (12.751, 2.143, (1.65, 21.4)),
    (4.411, 0.05, None),
    (4.712, 1.661, (1.583, 30.2)),  # 5
    (-2.99, -0.033, None),
    (0.0, 0.133, None),  # 7: stop
    (3.924, 1.566, (1.729, 54.7)),
    (-2.739, 0.01, None),
    (-2.834, 0.8, (1.847, 23.8)),  # 10
    (13.402, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.122, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-21.881, -1.3974e-02, -3.7843e-03, 7.0819e-04, -4.1705e-04, 2.8892e-05, 2.769e-05, -1.0114e-05),
    4: (5.6271, 2.3244e-02, 4.5052e-04, -3.682e-03, -9.8145e-04, 8.3737e-05, 6.9501e-05, -6.7525e-06),
    5: (-2.6337, 5.3677e-02, 6.1253e-03, -3.9981e-03, -1.5533e-03, 8.9816e-04, -3.4369e-05, -1.3133e-05),
    6: (-1.2068, 3.8272e-03, 1.7377e-03, 1.4177e-03, -1.3074e-04, 4.6725e-04, 0.0, 0.0),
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
