"""US8896937B1/embodiment-9: wide-angle lens, 4 elements, 1.2 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.2 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.004, None),  # 1: stop
    (1.606, 0.358, (1.544, 55.9)),
    (-0.725, 0.137, None),
    (-0.357, 0.18, (1.634, 23.8)),
    (-0.616, -0.104, None),  # 5
    (0.0, 0.134, None),
    (-0.876, 0.357, (1.544, 55.9)),
    (-0.506, 0.03, None),
    (0.615, 0.21, (1.535, 55.7)),
    (0.434, 0.35, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.156, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (12.152, -1.3867e+00, -1.0073e+01, 8.643e+02, -4.1434e+04, 8.5751e+05, -8.4923e+06, 3.1981e+07),
    3: (-0.88273, -1.4258e+00, -5.6713e+01, 1.542e+03, -2.4876e+04, 2.2815e+05, -1.1138e+06, 2.2011e+06),
    4: (-7.5616, -1.4148e+01, 1.3497e+02, -7.1227e+02, 5.6313e+01, 2.9845e+04, -2.0899e+05, 5.054e+05),
    5: (-22.1, 2.7029e+00, -6.6878e+01, 7.0315e+02, -4.1935e+03, 1.4667e+04, -2.918e+04, 2.5851e+04),
    7: (0.44911, 1.2485e+01, -1.5601e+02, 1.2579e+03, -6.4257e+03, 2.0289e+04, -3.6163e+04, 2.7608e+04),
    8: (-5.3255, -1.7883e+00, 2.0734e+01, -1.6453e+02, 7.4046e+02, -1.6917e+03, 1.8274e+03, -6.9867e+02),
    9: (-4.6601, 1.4414e+00, -1.0882e+01, 2.857e+01, -4.1616e+01, 3.6687e+01, -1.8787e+01, 4.3316e+00),
    10: (-3.6412, 9.5544e-01, -7.2427e+00, 1.9492e+01, -2.994e+01, 2.7095e+01, -1.3388e+01, 2.7663e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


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
