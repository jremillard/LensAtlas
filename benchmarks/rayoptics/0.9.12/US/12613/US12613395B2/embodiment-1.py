"""US12613395B2/embodiment-1: wide-angle lens, 6 elements, 3.41 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.41 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.4372, 0.855, (1.806, 40.7)),  # 1
    (3.4181, 3.6, None),
    (-31.2425, 0.7, (1.693, 53.2)),
    (7.9408, 1.509, None),
    (12.9662, 3.628, (2.002, 19.3)),  # 5
    (44.8779, 0.42, None),
    (0.0, 0.246, None),  # 7: stop
    (-14.0972, 3.219, (1.619, 63.9)),
    (-5.363, 1.235, None),
    (0.0, 1.21, None),  # 10
    (6.1996, 4.81, (1.619, 63.9)),
    (-4.9304, 0.1, None),
    (-5.334, 3.809, (2.002, 19.3)),
    (-14.6783, 0.805, None),
    (0.0, 0.9, (1.517, 64.2)),  # 15
    (0.0, 2.899, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.82044, 4.21479e-03, -2.67817e-04, 6.97831e-06, -8.60135e-08, 4.27907e-10),
    2: (-1.47008, 8.24354e-03, -1.63034e-04, -3.11717e-05, 1.66723e-06, -2.40246e-08),
    3: (0.0, 1.13296e-03, 3.15146e-04, -3.49448e-05, 1.27968e-06, -1.65856e-08),
    4: (4.33168, 1.12825e-03, 6.0972e-04, -2.5843e-05, 1.35828e-06, -1.48639e-07),
    5: (6.23176, 3.6773e-04, 1.38116e-04, -7.28537e-06, -7.12331e-08, -1.0785e-08),
    6: (0.0, 3.08656e-03, 2.46556e-04, -1.43604e-05, 3.04617e-06, -4.81447e-07),
    8: (0.0, 1.63274e-03, 2.19036e-04, -5.32827e-05, 9.34499e-06, -9.00778e-07),
    9: (0.985295, -5.26817e-04, 5.66444e-05, 1.69512e-06, -3.01453e-07, 1.81771e-08),
    11: (-1.43587, -4.9805e-04, 4.59172e-05, -1.65427e-06, 3.69667e-08, -3.5269e-10),
    12: (-0.806455, 1.07356e-03, 7.04063e-05, -5.01875e-06, 1.56285e-07, -1.64589e-09),
    13: (-0.706837, 1.1856e-03, 1.57847e-05, -2.19578e-06, 1.15237e-07, -1.80141e-09),
    14: (-7.45136, 1.08704e-03, -4.81748e-05, 1.38033e-06, -8.31239e-09, 2.21269e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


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
