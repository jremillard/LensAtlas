"""US9784945B1/embodiment-4: wide-angle lens, 4 elements, 2.49 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.49 / 2.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.037, 0.825, (1.544, 56)),  # 1
    (4.454, 1.418, None),
    (0.0, 0.119, None),  # 3: stop
    (3.821, 1.435, (1.544, 56)),
    (-0.94, 0.1, None),  # 5
    (-1.415, 0.42, (1.66, 20.4)),
    (-10.855, 0.161, None),
    (1.447, 0.466, (1.544, 56)),
    (1.816, 0.513, None),
    (0.0, 0.7, (1.517, 64.2)),  # 10
    (0.0, 0.913, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 7.437e-02, -1.7438e-02, 1.001e-03, 1.5968e-03, -5.4823e-04, 4.9435e-05),
    2: (-100.0, 2.4191e-01, -8.2712e-02, -4.2087e-02, 1.2039e-01, -7.4689e-02, 1.424e-02),
    4: (-21.931, -6.5459e-03, 1.443e-03, -3.3353e-01, 7.5674e-01, -1.2918e+00, 9.4339e-01),
    5: (-0.74292, 6.7713e-01, -1.5352e+00, 1.6911e+00, -9.8303e-01, 2.4648e-01, -1.1139e-02),
    6: (-0.34185, 9.7224e-01, -2.055e+00, 2.3818e+00, -1.7453e+00, 7.3731e-01, -1.2978e-01),
    7: (-100.0, 2.632e-01, -4.144e-01, 3.0497e-01, -1.316e-01, 3.2562e-02, -3.4717e-03),
    8: (-0.77398, -1.2652e-01, 3.0823e-02, -9.6254e-03, 2.7422e-03, -3.8313e-04, 1.5584e-05),
    9: (-0.72408, -5.3179e-02, -2.6914e-02, 2.0126e-02, -7.0692e-03, 1.3234e-03, -1.0096e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
