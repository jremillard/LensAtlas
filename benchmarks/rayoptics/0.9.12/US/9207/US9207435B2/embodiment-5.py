"""US9207435B2/embodiment-5: miniature camera lens, 5 elements, 2.59 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.59 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.144, 0.356, (1.535, 55.7)),  # 1
    (-20.185, 0.01, None),
    (0.0, 0.03, None),  # 3: stop
    (-11.373, 0.182, (1.65, 21.4)),
    (5.482, 0.304, None),  # 5
    (9.494, 0.229, (1.632, 23.4)),
    (13.582, 0.348, None),
    (-11.955, 0.313, (1.65, 21.4)),
    (12.67, 0.07, None),
    (1.136, 0.626, (1.535, 55.7)),  # 10
    (0.961, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.226, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.1784, -6.5246e-02, 2.3462e-01, -2.3789e+00, 6.5919e+00, -9.5708e+00, 2.3255e+00, 0.0),
    2: (-1.0, -1.7686e-01, -1.2539e-01, 6.0328e+00, -3.0979e+01, 5.4433e+01, -2.4238e+01, 0.0),
    4: (-26.095, -1.5792e-01, 6.6867e-01, 3.6742e+00, -3.0436e+01, 6.5309e+01, -2.6534e+01, 0.0),
    5: (-29.962, -1.1491e-01, 4.0119e-01, -1.05e+00, -2.4418e+00, 5.5013e-03, 9.4131e+00, 0.0),
    6: (3.4972, -4.6839e-01, -5.1654e-01, -2.7106e+00, 3.4931e+01, -1.6471e+02, 3.1777e+02, -2.2422e+02),
    7: (-29.633, -3.2948e-01, -9.7686e-02, -5.337e+00, 3.2349e+01, -8.5117e+01, 1.0488e+02, -4.4499e+01),
    8: (3.3974, 7.5347e-01, -2.8708e+00, 5.0689e+00, -6.6029e+00, 4.774e+00, -1.8942e+00, 5.3768e-01),
    9: (-1.0, 2.9253e-01, -7.899e-01, 8.1057e-01, -6.4099e-01, 3.8498e-01, -1.3263e-01, 1.8376e-02),
    10: (-1.4665, -8.9979e-01, 9.6687e-01, -6.4906e-01, 2.8481e-01, -7.7726e-02, 1.1889e-02, -7.782e-04),
    11: (-3.3207, -3.957e-01, 4.1633e-01, -3.5025e-01, 1.9217e-01, -6.2639e-02, 1.0799e-02, -7.5355e-04),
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
