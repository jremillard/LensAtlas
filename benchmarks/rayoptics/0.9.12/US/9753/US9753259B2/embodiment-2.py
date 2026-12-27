"""US9753259B2/embodiment-2: camera lens, 6 elements, 2.735 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.735 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.68576, 1.925649, (1.51633, 64.1)),  # 1
    (10.23352, 6.73208, None),
    (-87.4711, 2.680546, (1.565, 58)),
    (4.29011, 3.15605, None),
    (16.43326, 2.71495, (1.65, 21.4)),  # 5
    (-28.8397, 9.284019, None),
    (0.0, 0.965764, None),  # 7: stop
    (10.60194, 4.246021, (1.497, 81.61)),
    (-6.4705, 0.0, None),
    (-6.4705, 0.3, (2.00178, 19.32)),  # 10
    (-9.25725, 1.936724, None),
    (7.51081, 8.536279, (1.565, 58)),
    (84.39847, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.67751, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.569562, 1.21609e-05, -7.5734e-07, 2.15335e-09, -1.8173e-11),
    4: (-0.726312, -2.24545e-04, 2.35611e-06, 4.21195e-08, -4.71613e-09),
    5: (-0.468219, 1.70195e-04, 3.18952e-06, 2.51224e-08, 1.58208e-09),
    6: (-35.841629, -2.22348e-05, 1.33616e-06, 3.89089e-08, 7.32386e-10),
    12: (-0.647875, -5.26069e-05, -1.40961e-07, -1.84368e-09, -2.59433e-09),
    13: (50.0, 2.50535e-03, -2.35354e-05, 3.01405e-06, -2.23096e-07),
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
