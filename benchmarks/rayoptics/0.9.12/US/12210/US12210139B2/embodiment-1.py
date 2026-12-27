"""US12210139B2/embodiment-1: wide-angle lens, 10 elements, 6.04 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.04 / 1.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.1884, 0.7, (1.693, 53.2)),  # 1
    (5.3131, 1.604, None),
    (155.6026, 2.949, (1.923, 18.9)),
    (-21.6124, -0.089, None),
    (0.0, 0.492, None),  # 5: stop
    (-7.6921, 1.2, (1.834, 37.2)),
    (13.5364, 0.005, (1.514, 38.8)),
    (13.5364, 3.607, (1.729, 54.7)),
    (-7.9517, 0.863, None),
    (0.0, -0.763, None),  # 10
    (14.3764, 4.244, (1.693, 53.2)),
    (-9.7114, 0.1, None),
    (31.9435, 3.27, (1.729, 54.7)),
    (-10.4071, 0.005, (1.514, 38.8)),
    (-10.4071, 0.7, (1.785, 25.7)),  # 15
    (8.5669, 2.806, None),
    (10.8846, 5.149, (1.729, 54.7)),
    (67.0942, 1.5, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 0.536, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-18.7029, 1.95341e-03, -1.56216e-04, 7.99575e-06, -1.97156e-07, 1.67758e-09),
    2: (-1.0592, 3.76529e-03, -1.80436e-06, -8.39719e-06, 1.27215e-06, 1.10073e-08),
    11: (1.79495, -3.00656e-04, 2.48135e-06, -1.14612e-07, 2.64634e-09, -1.19775e-11),
    12: (0.168125, 1.73935e-04, 1.03669e-06, 5.79044e-08, -2.28915e-09, 5.09656e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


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
