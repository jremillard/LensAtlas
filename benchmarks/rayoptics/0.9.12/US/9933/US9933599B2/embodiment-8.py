"""US9933599B2/embodiment-8: miniature camera lens, 5 elements, 2.963 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.963 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.159675, None),  # 1: stop
    (1.62838, 0.349975, (1.565, 58)),
    (3.52515, 0.356676, None),
    (-5.22041, 0.2, (1.65, 21.4)),
    (-5.81363, 0.062994, None),  # 5
    (2.70541, 0.231519, (1.65, 21.4)),
    (3.5644, 0.222037, None),
    (-1.6661, 0.995981, (1.565, 58)),
    (-0.73139, 0.05, None),
    (1.97701, 0.380879, (1.65, 21.4)),  # 10
    (0.74303, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.899938, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.901187, 3.13191e-01, -3.57978e-01, 1.98448e-01, 2.83655e-01, -5.29652e-01, -2.06751e-08),
    3: (-6.211332, 9.44287e-03, -5.23222e-02, -1.63927e-01, 1.71183e-01, -3.63159e-01, 4.80581e-10),
    4: (-50.0, -1.08826e-01, -1.11693e-01, 4.20307e-02, -6.36198e-01, 7.83504e-01, -4.78932e-08),
    5: (-10.999188, -3.49158e-01, 4.01747e-01, -2.92187e-01, -9.38719e-01, 2.20287e+00, -1.04059e+00),
    6: (-1.90626, -4.74035e-01, 2.5606e-01, -4.92622e-01, -2.61313e-01, 1.58272e+00, -1.10368e+00),
    7: (-10.667225, -5.44263e-02, -1.71623e-01, 1.08391e-01, 9.03691e-02, -1.36406e-01, 3.96686e-02),
    8: (-0.364191, 1.29526e-01, 1.19642e-01, -7.92533e-02, -9.53152e-02, 1.02568e-01, -2.47482e-02),
    9: (-3.747481, -1.752e-01, 7.03414e-02, -1.56242e-02, -8.62865e-03, 2.53133e-03, 2.41719e-03),
    10: (0.422877, -1.94793e-01, 7.36794e-03, 1.72611e-02, -2.08182e-02, 8.77714e-03, -1.60355e-03),
    11: (-5.10378, -7.5418e-02, 9.33807e-03, -1.10257e-03, 6.84566e-05, -2.87435e-05, 2.6786e-06),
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
