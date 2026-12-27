"""US12306465B2/embodiment-2: miniature camera lens, 5 elements, 6.41 mm, f/1.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.41 / 1.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.06, None),  # 1: stop
    (9.4417, 2.251, (1.544, 56)),
    (-67.3738, 1.034, None),
    (-2.8426, 1.449, (1.686, 18.4)),
    (-4.12, 0.355, None),  # 5
    (3.8918, 2.9, (1.744, 44.8)),
    (-7.3899, 0.13, None),
    (-3.8342, 1.232, (1.66, 20.4)),
    (-4.8804, 0.305, None),
    (-2.9066, 0.5, (1.669, 19.5)),  # 10
    (-13.8845, 0.936, None),
    (0.0, 1.553, (1.517, 64.2)),
    (0.0, 0.279, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.269465, -2.60023e-03, -2.22426e-04, 1.41756e-05, -2.90722e-06, 0.0, 0.0),
    3: (-50.0, -4.85442e-03, -3.96751e-04, -1.97815e-05, 3.1264e-06, 0.0, 0.0),
    4: (-0.407134, 1.32763e-02, -1.8277e-03, 1.24765e-04, 8.9433e-08, 0.0, 0.0),
    5: (-3.23567, -1.18168e-03, -2.10877e-04, 2.15218e-05, -5.83658e-07, 0.0, 0.0),
    6: (-0.755472, -3.32218e-03, 1.00965e-04, -1.11426e-05, 2.67597e-07, 0.0, 0.0),
    7: (-4.27335, 1.25562e-03, -2.42892e-05, -6.75155e-06, 2.49787e-07, 0.0, 0.0),
    8: (-9.93159, 4.742e-03, -1.1076e-04, -1.36755e-05, -5.95415e-08, 3.89677e-08, 0.0),
    9: (-24.8707, 4.871e-03, -4.24343e-05, -1.8818e-05, -1.08326e-06, 1.04657e-07, 0.0),
    10: (-7.28358, 2.88877e-03, 3.99758e-04, -8.34473e-06, -1.44277e-06, -6.47163e-08, 5.0824e-09),
    11: (-50.0, 1.91976e-02, -1.54631e-03, 1.326e-04, 8.91826e-06, -2.31736e-06, 9.10358e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
