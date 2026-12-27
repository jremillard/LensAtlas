"""US9235031B2/embodiment-8: wide-angle lens, 5 elements, 2.24 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.24 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.8377, 0.23, (1.515, 57)),  # 1
    (1.345, 0.34, None),
    (0.0, 0.04, None),  # 3: stop
    (4.6538, 0.62, (1.515, 57)),
    (-3.368, 0.13, None),  # 5
    (7.9251, 0.23, (1.632, 23)),
    (2.7445, 0.14, None),
    (15.0, 1.2, (1.544, 56.5)),
    (-0.7035, 0.03, None),
    (1.6046, 0.43, (1.632, 23)),  # 10
    (0.5689, 0.41, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.1172, 4.1427e-01, -2.0107e-01, 1.3946e+00, -2.7129e+00, 3.1701e+00, -3.6504e-02),
    2: (2.3128, 4.2619e-01, 5.068e-01, -2.2617e+00, 1.0093e+01, -2.5367e-01, 3.9616e-04),
    4: (4.1555, -3.319e-02, -1.0939e-01, -1.9448e-01, -1.9872e-03, 1.7669e-01, -5.1647e-02),
    5: (12.567, -3.5839e-01, -2.1591e-01, -9.481e-02, 2.7002e-01, -3.6239e-01, -2.4597e-02),
    6: (-30.0, -5.9729e-01, 1.033e-01, -1.4988e-01, -3.07e-02, 4.1266e-01, -2.589e-02),
    7: (-30.0, -2.3819e-01, 1.1489e-01, 3.3383e-02, -7.6904e-02, 1.2892e-02, 1.0414e-02),
    8: (30.0, 3.7204e-02, -6.3315e-02, 1.0018e-01, -1.0751e-01, 6.1117e-02, -1.4889e-02),
    9: (-3.6774, -2.1441e-01, 1.7598e-01, -9.8957e-02, 2.7301e-02, 6.3911e-03, -2.8758e-03),
    10: (-5.4529, -2.0443e-01, 6.8815e-02, -3.2376e-02, 2.7952e-03, 1.2383e-04, -2.6701e-05),
    11: (-3.8215, -1.2284e-01, 4.6913e-02, -1.5818e-02, 3.04e-03, -2.9077e-04, 8.5589e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
