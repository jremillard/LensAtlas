"""US9606325B2/embodiment-5: miniature camera lens, 5 elements, 5.09 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.09 / 2.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.161, None),  # 1: stop
    (2.219, 0.527, (1.544, 55.9)),
    (-4.587, 0.057, None),
    (-11.902, 0.45, (1.639, 23.5)),
    (5.087, 0.375, None),  # 5
    (-2.371, 0.283, (1.544, 55.9)),
    (-2.4, 1.31, None),
    (10.245, 0.75, (1.544, 55.9)),
    (8.828, 0.219, None),
    (2.943, 0.649, (1.544, 55.9)),  # 10
    (1.722, 0.55, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.35589, 8.4096e-03, 1.4703e-02, -3.0489e-02, 5.786e-02, -3.1332e-02, 0.0),
    3: (9.2359, 8.9836e-02, -1.4829e-01, 2.5258e-01, -1.6953e-01, 8.6002e-03, 0.0),
    4: (28.553, 3.8166e-02, -1.6422e-01, 3.015e-01, -2.173e-01, 2.9168e-03, 0.0),
    5: (-15.271, -2.0012e-02, 4.4756e-02, -1.8022e-01, 4.7256e-01, -3.4744e-01, 6.0417e-03),
    6: (4.6204, 4.1789e-02, -6.5949e-03, 7.2862e-02, 2.4212e-01, -1.7851e-01, -6.5435e-03),
    7: (3.4741, 2.7678e-02, 7.6148e-04, 1.0756e-02, 1.1961e-01, -7.6186e-02, 0.0),
    8: (-72.365, 1.8822e-02, -5.4753e-02, 1.9475e-02, -2.1517e-03, -1.93e-03, 0.0),
    9: (20.282, 1.0352e-02, -4.2697e-02, 3.0125e-02, -9.5875e-03, 1.0875e-03, 0.0),
    10: (-2.7657, -1.5959e-01, 3.0496e-02, 1.655e-02, -8.5021e-03, 1.103e-03, 0.0),
    11: (-1.0548, -1.951e-01, 7.815e-02, -2.4884e-02, 5.4494e-03, -7.8841e-04, 5.5097e-05),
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
