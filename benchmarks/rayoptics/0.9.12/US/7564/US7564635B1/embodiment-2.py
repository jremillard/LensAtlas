"""US7564635B1/embodiment-2: miniature camera lens, 3 elements, 3.04 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.04 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (1.27257, 0.355, (1.544, 55.9)),
    (2.72255, 0.692, None),
    (-1.35999, 0.424, (1.544, 55.9)),
    (-1.24471, 0.05, None),  # 5
    (1.04656, 0.35, (1.544, 55.9)),
    (0.95836, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.1, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.389305, 6.14447e-02, 7.71456e-02, -1.13448e-02, 0.0, 0.0),
    3: (20.8228, -1.07163e-03, -5.47057e-01, 2.93527e+00, -9.1934e+00, 0.0),
    4: (-0.378636, 3.70316e-01, 1.42616e-01, -2.20086e+00, 5.62154e+00, -4.81422e+00),
    5: (-2.89933, 6.58893e-02, -4.88203e-03, -2.83119e-02, 3.78583e-01, -3.71796e-01),
    6: (-1.29472, -2.76837e-01, 3.34275e-02, -1.2731e-04, 4.82019e-02, -6.91957e-02),
    7: (-1.91756, -2.50759e-01, 1.03315e-01, -4.4082e-02, 1.64415e-03, -1.82834e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
