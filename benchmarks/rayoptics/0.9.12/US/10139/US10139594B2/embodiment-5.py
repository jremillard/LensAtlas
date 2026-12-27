"""US10139594B2/embodiment-5: camera lens, 4 elements, 10.01 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.01 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.322, None),  # 1: stop
    (4.068, 2.083, (1.515, 56.5)),
    (-9.203, 0.07, None),
    (27.027, 2.312, (1.66, 20.4)),
    (4.203, 0.441, None),  # 5
    (0.0, 0.55, None),
    (14.613, 1.1, (1.66, 20.4)),
    (22.104, 0.267, None),
    (-2.144, 0.491, (1.544, 55.9)),
    (-2.58, 1.5, None),  # 10
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 1.455, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36076, -4.8605e-03, 5.4652e-04, -1.8881e-03, 1.2782e-03, -5.0475e-04, 9.9403e-05, -7.808e-06),
    3: (16.002, -2.6441e-03, -3.2403e-03, 8.9801e-04, -1.3509e-04, 1.7644e-05, -8.804e-07, 0.0),
    4: (-90.0, 4.8172e-03, -1.9032e-03, 6.5221e-04, -2.3251e-04, 7.8595e-05, -9.6523e-06, 0.0),
    5: (3.7709, -4.7071e-04, 2.356e-03, -5.9822e-05, -2.0846e-04, 1.2164e-04, 0.0, 0.0),
    7: (42.592, -4.4567e-02, 3.8927e-04, -5.0241e-03, 2.7218e-03, -7.8515e-04, 1.1479e-04, 0.0),
    8: (47.501, -5.5462e-02, 1.8235e-02, -6.0498e-03, 1.1884e-03, -1.0509e-04, 3.2857e-06, 0.0),
    9: (-0.72004, 7.4794e-03, 6.2497e-02, -3.5463e-02, 1.0205e-02, -1.6639e-03, 1.4694e-04, -5.4724e-06),
    10: (-0.58392, 2.2963e-02, 3.0435e-02, -1.617e-02, 3.8909e-03, -5.1482e-04, 3.6222e-05, -1.0223e-06),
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
