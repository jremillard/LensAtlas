"""US10197772B2/embodiment-8: camera lens, 5 elements, 5.49 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.49 / 1.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.15, 1.291, (1.883, 40.8)),  # 1
    (-57.808, 3.592, None),
    (-2.853, 2.042, (1.639, 23.5)),
    (-12.035, 0.08, None),
    (29.824, 3.98, (1.834, 37.3)),  # 5
    (-5.705, -0.338, None),
    (0.0, 2.938, None),  # 7: stop
    (14.113, 2.973, (1.534, 55.9)),
    (-1.491, 0.28, None),
    (-0.952, 0.8, (1.639, 23.5)),  # 10
    (-2.007, 2.0, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.106, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.9974, 2.6023e-03, -1.3231e-04, 0.0, 0.0),
    4: (11.853, 1.1932e-02, -7.537e-05, 0.0, 0.0),
    8: (10.511, 2.0596e-03, 1.2859e-05, -1.3837e-05, 8.9429e-07),
    9: (-4.7531, -4.8626e-03, 1.7037e-04, -6.3155e-06, 5.0382e-06),
    10: (-3.3244, -5.7811e-05, -6.5332e-04, 1.2759e-04, -2.4531e-06),
    11: (-8.2065, 1.9934e-04, 2.4154e-04, 1.1865e-05, 0.0),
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
