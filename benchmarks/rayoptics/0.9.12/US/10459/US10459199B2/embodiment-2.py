"""US10459199B2/embodiment-2: wide-angle lens, 5 elements, 1.58 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.58 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (23.865, 0.772, (1.73, 54.7)),
    (2.906, 1.576, None),
    (-8.605, 2.087, (1.65, 21.4)),
    (-4.03, 0.819, None),  # 5
    (0.0, 0.292, None),  # 6: stop
    (3.042, 1.364, (1.544, 56)),
    (-1.649, 0.271, None),
    (-0.536, 0.46, (1.65, 21.4)),
    (-1.151, 0.048, None),  # 10
    (1.44, 1.076, (1.544, 56)),
    (100.001, 0.579, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.637, None),
    (0.0, 0.4, (1.517, 64.2)),  # 15
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-13.999, 2.7567e-03, -1.6497e-03, 1.3481e-04, 3.763e-06, -2.0582e-06, 1.7305e-07),
    5: (-14.878, -1.3001e-02, 1.4114e-03, -3.0746e-05, 3.3094e-06, -4.0263e-06, 4.6699e-07),
    7: (-21.017, 9.2974e-02, -1.0204e-01, 1.1967e-01, -1.7932e-01, 1.5787e-01, -6.6311e-02),
    8: (-2.906, -1.1179e-01, 5.2365e-02, -7.9011e-02, 2.2534e-02, 1.6631e-02, -8.9708e-03),
    9: (-2.1719, -1.3549e-01, 2.2614e-01, -1.4091e-01, 3.1965e-02, -3.4471e-03, 2.81e-03),
    10: (-4.0726, -3.9704e-02, 6.1901e-02, 2.6232e-03, -2.4558e-03, -3.586e-03, 1.2434e-03),
    11: (-6.1329, -5.1928e-03, 8.0771e-03, -5.6294e-03, 1.2269e-03, -1.7418e-05, -2.84e-05),
    12: (-496.39, 3.0019e-02, -1.0642e-02, 8.8311e-04, -1.0344e-04, 3.4817e-05, -7.787e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
