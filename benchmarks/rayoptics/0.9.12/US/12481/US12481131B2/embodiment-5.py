"""US12481131B2/embodiment-5: wide-angle lens, 8 elements, 4.26 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.26 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.66, 1.0, (1.772, 49.6)),  # 1
    (4.38, 2.32, None),
    (16.23, 1.36, (1.923, 18.9)),
    (0.0, 2.02, None),
    (-5.22, 2.6, (1.729, 54.7)),  # 5
    (-6.4, -0.43, None),
    (0.0, 0.53, None),  # 7: stop
    (10.63, 3.28, (1.717, 47.9)),
    (-4.4, 0.005, (1.514, 38.8)),
    (-4.4, 0.6, (1.762, 26.5)),  # 10
    (-312.5, 0.1, None),
    (7.32, 2.49, (1.618, 63.3)),
    (-30.98, 1.04, None),
    (0.0, -0.07, None),
    (34.9, 2.17, (1.693, 53.2)),  # 15
    (-10.87, 0.74, None),
    (-5.92, 0.6, (1.834, 37.2)),
    (-43.05, 1.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.159, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (90.0, -1.0196457e-03, 5.5871266e-05, -4.9770573e-06, 6.0764476e-07, -3.0002586e-08),
    16: (-7.27315, 2.2668913e-04, 3.564024e-06, 1.0049049e-05, -2.6740656e-07, 4.4728845e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 15, 8: 17}  # number: front surface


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
