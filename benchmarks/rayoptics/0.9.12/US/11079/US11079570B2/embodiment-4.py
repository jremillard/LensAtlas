"""US11079570B2/embodiment-4: miniature camera lens, 4 elements, 3.58 mm, f/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 20000.0
STOP = 3
EPD = 3.58 / 1.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.275, 0.313, (1.633, 19.4)),  # 1
    (0.892, 0.315, None),
    (0.0, -0.041, None),  # 3: stop
    (1.406, 1.211, (1.61, 23.5)),
    (-18.061, 0.306, None),  # 5
    (0.0, 0.528, None),
    (-1.028, 0.422, (1.633, 19.4)),
    (-0.842, 0.03, None),
    (1.588, 0.286, (1.633, 19.4)),
    (0.902, 0.7, None),  # 10
    (0.0, 0.21, (1.504, 64.2)),
    (0.0, 0.621, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.4548, 9.6083e-02, -1.6667e-01, 1.2257e-01, -5.5111e-02, 1.2588e-02, -1.0993e-03, 0.0),
    2: (-2.1238, -1.2888e-01, 8.5108e-02, -8.3258e-02, 3.9883e-02, -9.2674e-03, 8.8252e-04, 0.0),
    4: (-0.51219, -9.6801e-02, 5.4024e-02, -5.295e-02, 2.174e-02, -4.2976e-03, 3.0401e-04, 0.0),
    5: (-90.0, -1.8718e-02, 1.3301e-02, -1.8825e-02, 7.7786e-03, -1.3706e-03, 8.0124e-05, 0.0),
    7: (-3.165, -3.1484e-02, -5.9992e-02, 1.7705e-01, -1.3648e-01, 5.2852e-02, -1.0392e-02, 8.542e-04),
    8: (-3.5046, 1.8164e-01, -7.5467e-01, 1.4506e+00, -1.535e+00, 9.6746e-01, -3.356e-01, 4.9445e-02),
    9: (-4.8296, 7.5945e-02, -3.2362e-01, 3.865e-01, -2.8285e-01, 1.0092e-01, -9.4699e-03, -2.4286e-03),
    10: (-13.25, 3.2539e-01, -9.1368e-01, 1.3004e+00, -1.1748e+00, 6.3462e-01, -1.8669e-01, 2.2894e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
