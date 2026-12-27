"""US10310223B2/embodiment-12: miniature camera lens, 6 elements, 8.99 mm, f/2.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.99 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.85, None),  # 1: stop
    (3.196, 1.6, (1.544, 55.9)),
    (-11.877, 0.141, None),
    (-4.104, 0.4, (1.639, 23.3)),
    (12.144, 0.505, None),  # 5
    (1.963, 0.709, (1.66, 20.4)),
    (2.225, 2.155, None),
    (-1.308, 0.5, (1.639, 23.3)),
    (-1.875, 0.1, None),
    (7.916, 0.812, (1.544, 55.9)),  # 10
    (-3.229, 0.419, None),
    (-3.021, 0.983, (1.515, 56.5)),
    (-10.066, 1.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.859, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.092116, 3.0646e-04, -6.1711e-05, 0.0, 0.0, 0.0, 0.0),
    3: (22.242, 1.2768e-02, -9.0967e-04, -1.7983e-04, 4.0513e-05, 0.0, 0.0),
    4: (-22.41, 2.6269e-02, -4.1586e-03, 1.5079e-04, 1.9392e-05, 0.0, 0.0),
    5: (-50.774, 3.2729e-02, -2.3266e-03, 1.5746e-04, -6.1928e-05, 1.6018e-05, 0.0),
    6: (-3.569, 1.3057e-02, -7.8569e-04, 2.4389e-04, -1.5484e-04, 1.6476e-05, 0.0),
    7: (-1.1116, -1.6668e-02, 1.5712e-03, 4.31e-04, -5.7035e-04, 7.902e-05, 0.0),
    8: (-2.8738, -5.0856e-02, 2.2352e-02, -1.1795e-02, 3.3245e-03, -3.0698e-04, 0.0),
    9: (-4.7512, -4.5909e-02, 2.2003e-02, -8.6563e-03, 2.0331e-03, -1.8002e-04, 5.1313e-06),
    10: (8.2974, -3.4282e-02, 9.6734e-03, -2.7354e-03, 3.3692e-04, -1.5209e-05, 0.0),
    11: (0.15687, 3.2353e-02, 1.3218e-03, -1.5282e-03, 1.9805e-04, -7.5355e-06, 0.0),
    12: (-0.71699, 7.7633e-02, -1.6924e-02, 2.7254e-03, -3.0249e-04, 1.9304e-05, -5.0715e-07),
    13: (8.287, 2.2151e-02, -7.3593e-03, 1.3807e-03, -1.4232e-04, 6.8176e-06, -8.2786e-08),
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
