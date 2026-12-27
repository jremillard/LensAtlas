"""US10606033B2/table-19: miniature camera lens, 7 elements, 3.316 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.316 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (79.29254245, 1.99, (1.639, 44.87)),  # 1
    (9.844238877, 6.296, None),
    (-164.7285033, 2.485, (1.565, 58)),
    (5.376385792, 5.734, None),
    (23.47040742, 7.11, (1.648, 33.79)),  # 5
    (-16.90359516, 6.481, None),
    (0.0, 1.169, None),  # 7: stop
    (8.685880265, 4.789, (1.565, 58)),
    (-23.09032051, 0.05, None),
    (15.44890532, 1.272, (1.661, 20.4)),  # 10
    (3.806876475, 0.166, None),
    (5.162390835, 4.364, (1.565, 58)),
    (27.70469458, 1.991, None),
    (6.965522462, 4.028, (1.565, 58)),
    (41.08239212, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.771, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (12.8103, 1.523645e-05, -2.352972e-06, 2.77541e-08, -1.440192e-10),
    4: (-0.6469935, -4.295288e-05, -1.056579e-05, 7.161477e-08, -8.171101e-10),
    8: (-0.8696638, 2.89905e-04, 5.466115e-06, -1.002115e-07, 4.76386e-09),
    9: (7.740431, 1.881134e-04, -3.75048e-05, 1.464635e-06, -1.817766e-08),
    10: (-50.0, -2.122113e-03, 1.258015e-05, 2.174555e-07, 6.305449e-10),
    11: (-2.827263, -6.220064e-04, 2.39357e-05, -6.219053e-07, 2.194549e-08),
    12: (-1.446874, -5.00768e-04, 3.235235e-06, 1.233229e-06, -1.91461e-08),
    13: (-42.56547, -6.188593e-04, 4.045809e-05, -9.17447e-08, 3.374409e-08),
    14: (-3.515176, 1.863859e-04, -9.260614e-06, -2.717066e-07, 7.858183e-09),
    15: (42.54684, 1.061026e-04, -3.546982e-05, -1.854888e-07, 2.087855e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
