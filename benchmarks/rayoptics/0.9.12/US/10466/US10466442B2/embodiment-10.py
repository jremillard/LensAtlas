"""US10466442B2/embodiment-10: telephoto lens, 4 elements, 3.4 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 756.0
STOP = 1
EPD = 3.4 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.019, None),  # 1: stop
    (0.0, 0.328, (1.451, 67.8)),
    (0.0, 0.019, None),
    (0.0, 0.416, (1.508, 64.2)),
    (0.0, 0.101, None),  # 5
    (1.891, 0.756, (1.966, 25.5)),
    (4.85, 0.063, None),
    (0.842, 0.41, (1.634, 20.4)),
    (0.572, 0.747, None),
    (-1.896, 0.265, (1.634, 20.4)),  # 10
    (-2.272, 0.278, None),
    (-1.704, 0.631, (1.535, 56)),
    (-0.886, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.76922, 8.9115e-02, 1.0811e-01, -1.9393e-01, 1.4034e-01, 0.0),
    9: (-0.97888, 4.1375e-01, 3.9869e-01, -4.1744e-01, -2.8902e+00, 0.0),
    10: (0.36951, 1.2575e-01, -9.1451e-01, 5.8024e+00, -3.4377e+01, 0.0),
    11: (4.4648, 8.2668e-01, -3.9448e-01, 1.1866e+01, -3.8721e+01, 2.8948e+01),
    12: (1.2831, 4.7084e-01, -4.2016e-01, 5.5071e+00, -1.1334e+01, 7.0299e+00),
    13: (0.0062063, 4.956e-02, 8.7141e-02, -4.108e-02, 3.7008e-01, 8.4198e-01),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
