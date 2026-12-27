"""US10031317B2/embodiment-4: miniature camera lens, 3 elements, 3.67 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.67 / 2.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.28, None),  # 1: stop
    (1.144, 0.476, (1.544, 55.9)),
    (-5.629, 0.08, None),
    (-10.909, 0.891, (1.639, 23.5)),
    (1.53, 0.73, None),  # 5
    (-8.722, 0.694, (1.639, 23.5)),
    (-19.481, 0.0, None),
    (0.0, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.445, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.0377, 3.3692e-02, 3.1509e-01, -9.946e-01, 1.7197e+00, -9.879e-01, 0.0),
    3: (-53.155, 1.0478e-01, 3.8199e-02, -1.9832e-01, 8.2316e-01, -1.0114e+00, 0.0),
    4: (90.0, 1.3918e-01, 9.623e-02, -4.1739e-01, 8.2958e-01, -1.0153e+00, 0.0),
    5: (-74.101, 2.5404e+00, -2.147e+01, 1.4803e+02, -5.9528e+02, 1.2666e+03, -1.0836e+03),
    6: (9.3183, 9.6762e-03, -1.0889e+00, 3.8971e+00, -7.6961e+00, 8.4045e+00, -3.6295e+00),
    7: (65.346, 4.6102e-02, -6.7214e-01, 1.4048e+00, -1.6242e+00, 9.6282e-01, -2.2096e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
