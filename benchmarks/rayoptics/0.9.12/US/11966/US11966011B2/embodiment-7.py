"""US11966011B2/embodiment-7: wide-angle lens, 5 elements, 1 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 80.0
STOP = 7
EPD = 1 / 1.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.0, 1.0, (1.84, 42.9)),  # 1
    (3.778, 2.041, None),
    (6.031, 0.8, (1.56, 36.7)),
    (0.748, 0.901, None),
    (1.586, 1.465, (1.58, 30.8)),  # 5
    (4.634, 0.113, None),
    (0.0, 0.15, None),  # 7: stop
    (5.404, 1.34, (1.49, 70.4)),
    (-1.692, 0.512, None),
    (3.138, 1.785, (1.53, 56.7)),  # 10
    (-6.255, 0.56, None),
    (0.0, 0.7, (1.52, 64.2)),
    (0.0, 0.2382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.8453, -3.171e-02, 4.325e-03, -2.1e-04),
    4: (-0.7017, -1.5387e-01, -5.534e-02, 4.503e-03),
    5: (0.4869, -2.916e-02, -4.75e-02, 1.0628e-02),
    6: (-18.6436, 1.1292e-01, -1.1832e-01, 1.9508e-01),
    10: (-0.5165, -3.46e-03, -4.83e-03, -7.3e-04),
    11: (6.3114, 8.6128e-02, -3.431e-02, 3.598e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
