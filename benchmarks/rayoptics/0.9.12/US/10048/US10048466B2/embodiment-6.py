"""US10048466B2/embodiment-6: wide-angle lens, 6 elements, 2.54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.54 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.529, 1.735, (1.729, 54.5)),  # 1
    (3.075, 2.869, None),
    (-7.179, 2.4, (1.634, 23.8)),
    (-16.024, 0.831, None),
    (6.17, 3.213, (1.847, 23.8)),  # 5
    (4.426, 0.125, None),
    (0.0, 0.1, None),  # 7: stop
    (6.005, 2.868, (1.754, 52.3)),
    (-6.25, 0.1, None),
    (6.582, 3.198, (1.62, 60.3)),  # 10
    (-4.037, 0.08, None),
    (-3.776, 0.42, (1.66, 20.4)),
    (192.059, 0.758, None),
    (0.0, 0.85, (1.517, 64.2)),
    (0.0, 2.002, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-6.3753, 6.7133e-04, 8.337e-05, -2.3139e-06),
    4: (-2.803, 3.1591e-03, 9.56e-05, -3.2671e-06),
    12: (0.63102, 3.2602e-03, 2.4882e-04, 0.0),
    13: (20.0, 2.2761e-03, 2.6539e-04, -6.9401e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
