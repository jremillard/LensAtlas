"""US10048466B2/embodiment-3: wide-angle lens, 6 elements, 2.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.3 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.753, 0.6, (1.729, 54.5)),  # 1
    (3.452, 10.336, None),
    (-41.186, 2.373, (1.634, 23.8)),
    (24.388, 0.1, None),
    (5.612, 4.0, (1.847, 23.8)),  # 5
    (4.537, 0.175, None),
    (0.0, 0.1, None),  # 7: stop
    (5.104, 1.96, (1.754, 52.3)),
    (82.169, 0.1, None),
    (4.53, 3.628, (1.62, 60.3)),  # 10
    (-4.201, 0.108, None),
    (-4.816, 0.6, (1.66, 20.4)),
    (28.437, 1.217, None),
    (0.0, 0.85, (1.517, 64.2)),
    (0.0, 1.857, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-20.0, -5.6409e-05, 3.1076e-07, 0.0),
    2: (-0.53838, 6.7159e-05, 2.5432e-06, 0.0),
    3: (-20.0, 1.3637e-03, 2.6743e-05, -6.1896e-07),
    4: (10.0, 1.8849e-03, 5.616e-05, 7.7362e-08),
    12: (2.539, -6.5429e-03, 1.2512e-03, 0.0),
    13: (-20.0, -2.7501e-03, 1.2963e-03, -4.0331e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
