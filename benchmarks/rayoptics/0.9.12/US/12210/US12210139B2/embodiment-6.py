"""US12210139B2/embodiment-6: wide-angle lens, 10 elements, 6.48 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.48 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (160.0026, 0.7, (1.693, 53.2)),  # 1
    (5.7194, 2.011, None),
    (42.065, 2.227, (1.923, 20.9)),
    (-23.8861, -0.082, None),
    (0.0, 0.483, None),  # 5: stop
    (-8.395, 3.128, (1.847, 23.8)),
    (-175.4386, 0.005, (1.514, 38.8)),
    (-175.4386, 2.365, (1.729, 54.7)),
    (-8.6236, 0.491, None),
    (0.0, -0.441, None),  # 10
    (14.6621, 4.203, (1.806, 40.7)),
    (-11.1977, 0.05, None),
    (-188.6792, 3.231, (1.729, 54.7)),
    (-8.0719, 0.005, (1.514, 38.8)),
    (-8.0719, 0.7, (1.805, 25.5)),  # 15
    (9.4058, 1.491, None),
    (12.3839, 4.985, (1.729, 54.7)),
    (-196.0784, 1.5, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 2.049, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-95.0, 1.9065e-03, -1.5739e-04, 8.38189e-06, -2.32138e-07, 2.52835e-09),
    2: (-1.53989, 3.77588e-03, -2.97686e-05, -7.16523e-06, 1.26619e-06, -1.77876e-08),
    11: (2.3241, -1.91023e-04, 3.1202e-06, -1.35758e-07, 4.41087e-09, -1.93072e-11),
    12: (0.0501794, 2.26127e-04, 2.39755e-06, 2.25216e-08, -1.74476e-09, 9.2703e-11),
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
