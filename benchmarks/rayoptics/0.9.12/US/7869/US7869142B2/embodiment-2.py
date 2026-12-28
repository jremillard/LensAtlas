"""US7869142B2/embodiment-2: miniature camera lens, 4 elements, 4.97 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.97 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.166, None),  # 1: stop
    (2.0, 0.76, (1.623, 58.2)),
    (20.4664, 0.139, None),
    (100.0, 0.55, (1.632, 23.4)),
    (3.9779, 0.794, None),  # 5
    (-3.1682, 0.633, (1.53, 55.8)),
    (-3.6044, 0.07, None),
    (2.16543, 1.037, (1.53, 55.8)),
    (2.00139, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.3, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.176955, 2.13829e-03, 4.07278e-03, -7.67581e-03, 5.76963e-03, 0.0),
    3: (0.0, -1.42959e-02, -1.03469e-03, -1.07787e-02, 2.76449e-02, 0.0),
    4: (0.0, -8.4304e-03, -2.20983e-02, 2.10281e-02, 2.39209e-02, -7.7664e-03),
    5: (3.89792, 3.32629e-02, -3.23436e-02, 3.88824e-02, -1.57306e-02, 7.42016e-03),
    6: (-40.4977, 3.36439e-02, -4.2883e-02, 2.05715e-02, -5.71321e-03, -1.57644e-03),
    7: (0.275125, -1.02319e-02, 2.00185e-02, -4.97769e-03, -6.68014e-04, 0.0),
    8: (-13.2393, -7.70966e-02, 1.54346e-02, 3.48639e-05, -8.80881e-04, 9.71317e-05),
    9: (-66.5353, -4.78872e-02, 8.9269e-03, -1.67952e-03, 1.56288e-04, -7.12682e-06),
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
