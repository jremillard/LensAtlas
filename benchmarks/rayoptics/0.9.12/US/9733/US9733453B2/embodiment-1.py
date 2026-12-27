"""US9733453B2/embodiment-1: miniature camera lens, 6 elements, 4.71 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.71 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.946, 0.716, (1.544, 55.9)),  # 1
    (10.787, 0.115, None),
    (0.0, 0.038, None),  # 3: stop
    (4.028, 0.277, (1.64, 23.3)),
    (2.139, 0.38, None),  # 5
    (-33.05, 0.48, (1.544, 55.9)),
    (-3.842, 0.045, None),
    (6.135, 0.261, (1.544, 55.9)),
    (5.492, 0.523, None),
    (-1.129, 0.33, (1.64, 23.3)),  # 10
    (-1.497, 0.05, None),
    (2.352, 1.431, (1.535, 55.7)),
    (2.346, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.504, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.12376, -4.8953e-04, 3.6053e-03, -4.9337e-03, -1.3998e-03, 3.5748e-03, -1.8484e-03, 0.0),
    2: (-29.648, -5.5703e-02, 5.3408e-02, -3.104e-02, 5.0203e-03, 5.8242e-04, -3.9251e-04, 0.0),
    4: (-30.0, -8.8932e-02, 8.8695e-02, -1.7762e-02, -2.4531e-02, 1.9311e-02, -4.5225e-03, 0.0),
    5: (-8.7875, 5.6313e-03, 2.7231e-02, 2.0834e-02, -2.9247e-02, 1.5494e-02, -8.9284e-04, 0.0),
    6: (-15.749, -1.9923e-02, -3.559e-02, 2.5682e-02, -4.9219e-02, 3.577e-02, 0.0, 0.0),
    7: (1.9052, -2.602e-02, -2.4936e-02, -3.9548e-03, 9.1131e-05, 7.1888e-03, 0.0, 0.0),
    8: (2.1589, -6.9536e-02, -1.8e-02, 2.9052e-03, 2.2083e-03, 1.8215e-03, 1.3757e-03, -1.3361e-03),
    9: (-1.0, -4.1072e-02, -1.174e-02, 4.8075e-03, 1.9469e-03, -8.3419e-04, -9.5945e-05, 0.0),
    10: (-5.2029, -3.1473e-02, 2.114e-03, 1.5473e-02, -4.4506e-03, 4.7068e-05, 1.0676e-04, -1.2244e-05),
    11: (-0.8885, 5.2415e-02, -1.4562e-02, 6.3355e-03, 1.1385e-03, -2.7117e-04, -1.3595e-04, 2.4027e-05),
    12: (-23.222, -6.3026e-02, 2.6051e-02, -1.1264e-02, 3.7636e-03, -7.0301e-04, 6.6366e-05, -2.502e-06),
    13: (-7.2949, -2.9256e-02, 8.4586e-03, -2.3987e-03, 4.4706e-04, -5.1986e-05, 3.4192e-06, -9.4722e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
