"""US11977273B2/embodiment-9: miniature camera lens, 3 elements, 1.3 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.3 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.058, None),  # 1: stop
    (0.52, 0.227, (1.544, 56)),
    (1.38, 0.202, None),
    (-0.494, 0.203, (1.544, 56)),
    (-0.466, 0.027, None),  # 5
    (0.701, 0.17, (1.643, 22.5)),
    (0.553, 0.065, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.232, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.059, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19206, 1.416e+00, -6.3755e+01, 2.4044e+03, -4.7476e+04, 5.1994e+05, -2.9397e+06, 6.7618e+06),
    3: (11.7, -2.4424e-02, 8.1015e+00, -2.7674e+02, 3.2535e+03, -9.4937e+03, 3.466e+04, -7.276e+05),
    4: (0.16033, -3.697e+00, 2.5832e+02, -1.206e+04, 2.9945e+05, -4.0901e+06, 2.9705e+07, -8.9416e+07),
    5: (-0.4342, -1.6482e+01, 5.0237e+02, -9.4165e+03, 1.1481e+05, -8.5777e+05, 3.6123e+06, -6.4537e+06),
    6: (-44.286, -8.0384e+00, 1.2245e+02, -1.3668e+03, 9.7879e+03, -4.3362e+04, 1.0454e+05, -1.0257e+05),
    7: (-4.3572, -7.2572e+00, 6.5552e+01, -4.2117e+02, 1.7034e+03, -4.165e+03, 5.4785e+03, -2.9413e+03),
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
