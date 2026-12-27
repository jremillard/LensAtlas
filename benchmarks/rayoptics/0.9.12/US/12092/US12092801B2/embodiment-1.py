"""US12092801B2/embodiment-1: telephoto lens, 8 elements, 12.9 mm, f/3.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 12.9 / 3.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.2905, 1.2835, (1.618, 63.39)),  # 1
    (-68.5775, 2.337, None),
    (-27.3535, 0.354, (1.755, 27.58)),
    (13.6942, 0.2523, None),
    (8.6676, 0.9606, (1.544, 56.11)),  # 5
    (5.1209, 1.5042, None),
    (12.2059, 0.8998, (1.671, 19.24)),
    (77.404, 14.7505, None),
    (8.7959, 1.0, (1.618, 63.39)),
    (-32.2079, 0.03, None),  # 10
    (7.6365, 1.0, (1.658, 50.88)),
    (30.3382, 0.3657, None),
    (-61.8517, 1.9, (1.717, 29.62)),
    (4.9794, 0.3981, None),
    (0.0, 0.5, None),  # 15: stop
    (11.5589, 0.9633, (1.544, 56.11)),
    (123.3922, 11.5277, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.8634, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, -2.23e-03, 2e-05),
    6: (0.0, -3.07e-03, 1e-05),
    7: (0.0, -1.1e-04, 2e-05),
    8: (0.0, -2e-04, 2e-05),
    16: (0.0, -2.5e-04, -1e-05),
    17: (0.0, -1.6e-04, -2e-05),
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
