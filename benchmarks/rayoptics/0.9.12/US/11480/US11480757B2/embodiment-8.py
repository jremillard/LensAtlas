"""US11480757B2/embodiment-8: telephoto lens, 3 elements, 28.21 mm, f/3.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.21 / 3.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.79, 1.487, (1.566, 37.4)),  # 1
    (25.949, 0.077, None),
    (9.835, 1.214, (1.614, 26)),
    (3.96, 1.192, None),
    (25.413, 1.1, (1.804, 46.6)),  # 5
    (-40.0, -0.03, None),
    (0.0, 5.0, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.775, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.89064, 1.0567e-04, -1.6828e-04, 2.984e-05, -2.3569e-06, 7.2014e-08, 3.4569e-10, -4.7557e-11),
    2: (0.0, -4.0621e-03, 1.1054e-03, -1.6501e-04, 1.5075e-05, -8.5628e-07, 2.7889e-08, -4.0131e-10),
    3: (0.0, -6.3178e-03, 1.6137e-03, -2.6694e-04, 2.6357e-05, -1.5405e-06, 4.9646e-08, -6.8319e-10),
    4: (0.0, -4.7849e-03, 4.8503e-04, -1.2656e-04, 1.7133e-05, -1.4293e-06, 6.6785e-08, -1.4529e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
