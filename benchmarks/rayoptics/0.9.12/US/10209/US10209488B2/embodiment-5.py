"""US10209488B2/embodiment-5: wide-angle lens, 5 elements, 2.25 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.25 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.239, 0.348, (1.545, 56)),  # 1
    (-43.683, 0.929, None),
    (0.0, -0.034, None),  # 3: stop
    (2.895, 0.919, (1.544, 56)),
    (-1.59, 0.029, None),  # 5
    (5.073, 0.21, (1.65, 21.8)),
    (2.181, 0.524, None),
    (-2.695, 0.796, (1.544, 56)),
    (-0.947, 0.237, None),
    (2.263, 0.522, (1.639, 23.5)),  # 10
    (0.839, 0.6, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.15125, 2.5335e-01, -1.26e-01, 4.0147e-02, 2.5732e-03, -5.2481e-03, 8.6318e-04, 0.0),
    2: (90.0, 2.4055e-01, 2.7892e-01, -8.37e-01, 1.0575e+00, -5.4393e-01, 8.5675e-02, 0.0),
    4: (-44.484, 2.2938e-01, -5.2003e-01, 8.4359e-01, -1.1344e+00, 5.8003e-01, 0.0, 0.0),
    5: (-0.57801, 5.8551e-02, -6.8621e-01, 1.8592e+00, -2.459e+00, 1.1016e+00, 0.0, 0.0),
    6: (4.3154, -1.4821e-01, -4.4419e-01, 1.1379e+00, -1.2571e+00, 4.7532e-01, -7.8179e-03, 0.0),
    7: (-1.2291, -1.6584e-01, 6.046e-03, 1.696e-01, -2.2322e-01, 1.2797e-01, -2.811e-02, 0.0),
    8: (0.82788, 6.0835e-02, -2.7916e-01, 7.5913e-01, -8.703e-01, 5.3777e-01, -1.7674e-01, 2.3847e-02),
    9: (-1.2595, 3.2861e-02, 2.8054e-02, -1.5776e-01, 2.4705e-01, -1.4338e-01, 3.6013e-02, -3.3528e-03),
    10: (-84.187, -8.8709e-02, 9.9902e-03, 2.4106e-02, -2.3871e-02, 9.1966e-03, -1.5726e-03, 9.944e-05),
    11: (-6.2788, -5.9586e-02, 2.5669e-02, -8.9247e-03, 2.0157e-03, -2.7395e-04, 1.9993e-05, -5.9794e-07),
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
