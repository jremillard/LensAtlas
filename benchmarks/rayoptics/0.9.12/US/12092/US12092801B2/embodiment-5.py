"""US12092801B2/embodiment-5: telephoto lens, 8 elements, 12.9 mm, f/3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 12.9 / 3.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-73.4531, 1.2089, (1.618, 63.39)),  # 1
    (-13.5726, 0.03, None),
    (-27.1643, 0.354, (1.755, 27.58)),
    (14.5843, 0.8097, None),
    (8.6164, 0.6, (1.544, 56.11)),  # 5
    (7.8151, 0.8717, None),
    (11.2496, 0.7277, (1.671, 19.24)),
    (15.9112, 17.245, None),
    (9.3778, 0.8745, (1.618, 63.39)),
    (1464.2189, 0.03, None),  # 10
    (6.4609, 1.0, (1.658, 50.88)),
    (21.158, 0.3205, None),
    (53.0806, 1.9, (1.717, 29.62)),
    (4.5389, 0.4938, None),
    (0.0, 0.5, None),  # 15: stop
    (14.0449, 1.0421, (1.544, 56.11)),
    (-82.9117, 11.03, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 1.8523, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -2.55e-03, 0.0),
    6: (0.0, -2.89e-03, 2e-05),
    7: (0.0, -2.7e-04, 3e-05),
    8: (0.0, -1.3e-04, 2e-05),
    16: (0.0, -2.4e-04, 0.0),
    17: (0.0, -1.9e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 16}  # number: front surface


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
