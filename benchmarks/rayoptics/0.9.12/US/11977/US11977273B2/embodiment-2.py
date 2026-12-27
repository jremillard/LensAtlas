"""US11977273B2/embodiment-2: miniature camera lens, 3 elements, 1.26 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.26 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.066, None),  # 1: stop
    (0.595, 0.288, (1.544, 56)),
    (-7.403, 0.135, None),
    (-0.365, 0.155, (1.643, 22.5)),
    (-0.423, 0.121, None),  # 5
    (1.114, 0.193, (1.544, 56)),
    (0.732, 0.103, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.13, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6053, -8.5255e-01, 4.2525e+01, -6.8305e+02, 5.0635e+03, -5.465e+04, 6.3839e+05, -3.064e+06),
    3: (63.351, -1.3898e+00, -3.6562e+01, 1.9974e+02, 6.5645e+02, -6.2402e+03, -6.892e+04, 2.8933e+05),
    4: (-0.88292, -1.3801e+00, 1.6213e+01, 7.6463e+02, -6.0966e+03, 2.6883e+03, 5.6132e+04, -1.944e+05),
    5: (-2.7475, -3.2866e+00, 4.4679e+01, 4.9672e+01, 6.9302e+02, -7.7977e+03, 5.5869e+03, -1.017e+04),
    6: (2.7352, -5.1094e+00, 2.3024e+01, -8.6378e+01, 1.0846e+01, 6.1827e+02, -3.8048e+02, -5.1441e+03),
    7: (-10.89, -1.8046e+00, 4.2517e+00, -9.1283e+00, 7.5839e+00, -6.9477e+01, 3.1037e+02, -4.5063e+02),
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
# From surface 7, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
