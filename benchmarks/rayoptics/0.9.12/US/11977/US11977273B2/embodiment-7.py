"""US11977273B2/embodiment-7: miniature camera lens, 3 elements, 1.35 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.35 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.054, None),  # 1: stop
    (0.812, 0.24, (1.544, 56)),
    (7.354, 0.255, None),
    (-0.734, 0.34, (1.544, 56)),
    (-0.394, 0.021, None),  # 5
    (1.025, 0.21, (1.642, 22.5)),
    (0.432, 0.201, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1393, -7.3926e-01, 1.8625e+01, -2.2619e+02, 7.4916e+02, 5.3269e+03, -3.2677e+04, 1.5279e+04),
    3: (-0.6103, 3.7318e-01, -1.2873e+01, 2.0059e+02, -1.5104e+03, 7.4356e+03, -3.5126e+03, -8.2314e+04),
    4: (0.22647, 1.3237e+00, -3.6706e+01, 3.4957e+02, -1.8986e+03, 1.0237e+04, -2.7348e+04, 1.1181e+04),
    5: (-3.2676, -2.6809e+00, 3.9478e+00, -1.8309e+00, -7.1354e+00, 3.946e+02, -6.175e+02, 2.3095e+02),
    6: (-3.8347, -3.4322e+00, 7.1935e+00, -5.4098e+00, 1.1498e+01, -7.0522e+01, -1.9064e+01, -5.6151e+01),
    7: (-5.3534, -1.8281e+00, 4.4218e+00, -5.1237e+00, -2.932e+00, 1.1543e+01, -9.4739e+00, 2.0518e+00),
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
