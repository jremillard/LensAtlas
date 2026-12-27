"""US8917458B2/embodiment-9: miniature camera lens, 5 elements, 2.9 mm, f/2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.9 / 2.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.029, None),  # 1: stop
    (2.17202, 0.436, (1.64, 60.1)),
    (-158.5378, 0.295, None),
    (-8.0952, 0.275, (1.634, 23.8)),
    (3.2863, 0.132, None),  # 5
    (4.4714, 0.486, (1.544, 55.9)),
    (6.4126, 0.185, None),
    (2.82499, 0.656, (1.544, 55.9)),
    (-1.12384, 0.251, None),
    (4.0545, 0.285, (1.544, 55.9)),  # 10
    (0.74367, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-15.6149, 1.49593e-01, -3.42639e-01, 4.71242e-01, -7.29027e-01, -9.42319e-02, 0.0),
    3: (-1.0, -1.32482e-01, -1.85377e-01, 1.54444e-01, -4.30917e-01, -5.79922e-03, 0.0),
    4: (-1.0, -3.43935e-01, -2.92199e-02, -1.0459e-02, -4.93991e-01, 8.66233e-01, -2.28404e-01),
    5: (-33.6827, -1.35259e-01, -8.39685e-02, 2.4926e-01, -4.642e-01, 3.75974e-01, -8.37309e-02),
    6: (3.0, -1.55525e-01, -6.99311e-02, 2.29237e-01, -3.88807e-01, 2.64543e-01, -3.43715e-02),
    7: (-20.0, -3.38715e-01, -5.05928e-02, 1.49005e-01, -6.82267e-02, 3.63971e-02, -1.28828e-03),
    8: (-10.5416, -6.04701e-02, 3.16166e-02, -2.20385e-01, 3.09543e-01, -1.67664e-01, 3.21657e-02),
    9: (-6.6184, 7.00041e-02, 1.1621e-01, -1.3534e-01, 6.31883e-02, -1.70825e-02, 2.40018e-03),
    10: (-1.0, -2.29191e-01, 6.33052e-02, 3.24809e-02, -1.71171e-02, -3.78423e-03, 1.9431e-03),
    11: (-4.04352, -1.51281e-01, 6.82547e-02, -1.93677e-02, 2.98847e-03, -4.63167e-04, 5.48916e-05),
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
