"""US8982483B2/embodiment-4: miniature camera lens, 4 elements, 4.34 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.34 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (1.61236, 0.625, (1.544, 55.9)),
    (13.4771, 0.357, None),
    (-1.83372, 0.451, (1.633, 23.4)),
    (-3.6792, 0.617, None),  # 5
    (5.848, 0.85, (1.544, 55.9)),
    (-2.57002, 0.732, None),
    (-0.53146, 0.368, (1.53, 55.8)),
    (-0.83591, 0.4, None),
    (0.0, 0.2, (1.516, 64.1)),  # 10
    (0.0, 0.555, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.6967, 2.16327e-02, -3.48686e-02, 8.4545e-02, -1.18608e-01, 1.5952e-03),
    3: (6.63067, -5.56811e-02, -1.07224e-01, 2.89332e-02, -4.95659e-02, -1.41754e-03),
    4: (2.09961, -3.3928e-02, 3.08997e-02, 4.20019e-02, 6.62167e-02, -5.19517e-04),
    5: (6.27084, -3.59175e-03, 4.9875e-02, 2.97319e-02, 3.47707e-02, -7.48993e-03),
    6: (4.13705, -6.39515e-02, 1.23186e-04, -8.21483e-03, -1.46453e-03, 6.3155e-04),
    7: (-2.62461, -4.62482e-02, -2.54651e-02, 2.19546e-02, -6.86056e-03, 8.12357e-04),
    8: (-1.62426, 1.3525e-02, 1.20152e-02, 3.86916e-03, -2.17725e-03, 2.47604e-04),
    9: (-2.32671, 9.5314e-02, -2.04111e-02, -1.00582e-04, 3.47033e-04, -1.30068e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
