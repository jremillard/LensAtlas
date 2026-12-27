"""US10795123B2/embodiment-2: wide-angle lens, 6 elements, 1.32 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.32 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.349, 1.262, (1.587, 61.3)),  # 1
    (4.329, 2.006, None),
    (-11.054, 1.022, (1.544, 56)),
    (3.494, 2.047, None),
    (-22.945, 3.6, (1.669, 19.5)),  # 5
    (-5.59, 1.641, None),
    (0.0, 0.065, None),  # 7: stop
    (3.298, 2.476, (1.544, 56)),
    (-1.133, 0.03, (1.485, 53.2)),
    (-1.134, 0.692, (1.639, 23.5)),  # 10
    (-3.08, 1.74, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 1.003, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.473, 1.7965e-04, -1.5965e-06, 4.2501e-08, -2.4147e-10, 0.0),
    2: (-0.33, 4.6578e-04, -2.5709e-05, -1.2212e-05, 7.1465e-07, 0.0),
    3: (-98.979, 1.2006e-02, -1.1286e-03, 7.3309e-05, -3.3628e-06, 6.3603e-08),
    4: (0.50713, 1.967e-02, -4.9483e-04, 7.7724e-04, -5.7737e-05, -1.4906e-05),
    5: (95.63, -3.8915e-03, 2.3199e-04, -1.5501e-05, -8.9198e-07, 0.0),
    6: (0.23947, -1.0483e-04, -2.2288e-04, 2.1848e-04, -3.1931e-05, 0.0),
    8: (-2.971, 1.4046e-02, -1.8439e-03, 3.3785e-03, -1.2218e-03, 0.0),
    9: (-0.40967, -9.6365e-02, 9.8575e-02, 1.6837e-02, -6.5328e-02, 2.5476e-02),
    10: (-0.82539, -1.2059e-01, 9.2014e-02, -3.1057e-02, -1.7678e-02, 9.3746e-03),
    11: (-1.1547, -1.4479e-03, 9.162e-03, -3.1946e-03, 5.2352e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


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
