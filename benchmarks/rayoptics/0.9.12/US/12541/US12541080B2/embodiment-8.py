"""US12541080B2/embodiment-8: telephoto lens, 4 elements, 19.34 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 19.34 / 3.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.674, None),  # 1: stop
    (4.6575, 2.2, (1.534, 56)),
    (-35.9002, 0.437, None),
    (-3.0743, 1.394, (1.669, 19.5)),
    (-17.929, 0.041, None),  # 5
    (3.1643, 0.853, (1.669, 19.5)),
    (9.4178, 0.104, None),
    (0.0, 0.567, None),
    (-5.2822, 1.03, (1.614, 25.6)),
    (-19.3425, 6.411, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 5.848, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.480938, 3.1359896e-04, -1.7892383e-04, -3.3565624e-06, 3.7690834e-06, -8.4326086e-07, 4.1913643e-08, 0.0),
    3: (69.7476, 1.6750973e-02, -6.9771525e-03, 1.5323703e-03, -2.1360528e-04, 2.4991094e-05, -3.5676402e-06, 2.6537595e-07),
    4: (-11.9706, 1.6314266e-02, -8.6343986e-03, 2.8935999e-03, -6.2744936e-04, 9.2827509e-05, -9.4058545e-06, 4.7317003e-07),
    5: (49.6496, 1.2625311e-02, -6.8483613e-03, 2.0243088e-03, -2.5398632e-04, 2.3629282e-06, 1.5655723e-06, -3.360668e-08),
    6: (-5.76419, -1.4047248e-02, 5.867901e-03, -2.3816928e-03, 4.9323604e-04, 1.2169729e-05, -1.8147011e-05, 1.8190152e-06),
    7: (-12.6903, -1.9831947e-02, 1.0146324e-02, -4.6081093e-03, 1.1353431e-03, -8.3120376e-05, -1.3318446e-05, 1.9857787e-06),
    9: (-29.6435, -3.012321e-02, 1.2397627e-02, -6.1215903e-03, 2.0808928e-03, -4.5456215e-04, 5.6035522e-05, -3.0306617e-06),
    10: (-99.0, -5.0239549e-04, -2.0900636e-04, 8.7039594e-05, -3.9314591e-05, 8.6484035e-06, -9.1418944e-07, 3.6388728e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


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
