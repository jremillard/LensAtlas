"""US9599793B2/embodiment-4: miniature camera lens, 6 elements, 3.215 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.215 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1076, None),  # 1: stop
    (2.11738, 0.266827, (1.565, 58)),
    (5.3512, 0.632352, None),
    (-70.376, 0.23, (1.65, 21.4)),
    (8.30937, 0.05, None),  # 5
    (7.33317, 0.704856, (1.565, 58)),
    (6.2655, 0.179753, None),
    (-71.3253, 0.832052, (1.565, 58)),
    (-3.00366, 0.05, None),
    (3.39743, 0.688338, (1.583, 30.2)),  # 10
    (-0.88643, 0.05, None),
    (-3.71543, 0.341582, (1.65, 21.4)),
    (0.86762, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.390114, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.486403, 2.04365e-02, -2.2314e-04, -1.38724e-02, -3.43174e-02, 0.0, 0.0),
    3: (20.037896, -2.64263e-02, -4.14775e-02, 2.90103e-02, -9.51296e-02, 0.0, 0.0),
    4: (-47.836825, -6.23748e-02, -8.13771e-02, 4.58996e-02, -5.48557e-02, 0.0, 0.0),
    5: (-29.024308, -4.89634e-02, -1.98137e-02, 3.31295e-03, 5.63444e-03, 0.0, 0.0),
    6: (-50.0, -7.36367e-02, 1.49424e-02, 6.2523e-03, -2.22654e-03, 0.0, 0.0),
    7: (-50.0, -5.44326e-02, 1.26389e-04, -9.65532e-03, 1.31869e-03, 0.0, 0.0),
    8: (-50.0, 3.1055e-02, -1.53251e-02, -6.4436e-04, 4.32109e-04, 1.12574e-05, -1.67195e-05),
    9: (0.852, -6.78629e-03, 6.69398e-03, 8.22081e-04, -2.79839e-04, -2.83487e-06, -2.29381e-06),
    10: (-50.0, -9.52025e-02, -5.50756e-05, 1.93277e-03, 3.34627e-04, 1.22764e-04, -1.18112e-05),
    11: (-4.524978, -4.66619e-02, 3.84923e-03, 1.04105e-03, 4.71334e-06, 0.0, 0.0),
    12: (-50.0, 5.85686e-03, 2.44221e-03, -2.20103e-03, -1.06522e-04, 6.83844e-06, -2.53079e-07),
    13: (-4.286435, -2.63594e-02, 3.69409e-03, -1.35587e-04, -5.32157e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
