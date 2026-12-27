"""US9001435B2/embodiment-8: miniature camera lens, 5 elements, 3.71 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.71 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.351, None),  # 1: stop
    (1.352, 0.708, (1.544, 55.9)),
    (13.394, 0.072, None),
    (-13.062, 0.232, (1.639, 23.5)),
    (6.508, 0.38, None),  # 5
    (-72.315, 0.283, (1.614, 25.6)),
    (14.986, 0.25, None),
    (16.504, 0.387, (1.64, 23.3)),
    (81.301, 0.179, None),
    (1.983, 0.75, (1.53, 55.8)),  # 10
    (1.5, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.417, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.076268, -5.4113e-02, 2.0631e-01, -4.8142e-01, 5.6813e-01, -2.8405e-01, 6.5859e-03, 0.0),
    3: (-6.9132, -1.1709e-02, -2.5573e-01, 1.1979e+00, -2.4216e+00, 1.9735e+00, -5.8983e-01, 0.0),
    4: (5.0, -3.7084e-03, -1.8187e-02, 7.8695e-01, -2.0836e+00, 1.8263e+00, -5.1371e-01, 0.0),
    5: (-3.2253, 3.1545e-02, 2.3309e-01, -1.2676e-01, -7.9202e-02, -6.9743e-02, 2.7078e-01, 0.0),
    6: (5.0, -2.4381e-01, 5.2013e-02, -2.4545e-01, 3.017e+00, -8.7135e+00, 1.0096e+01, -4.1658e+00),
    7: (-29.3, -2.0379e-01, -1.54e-02, -8.0343e-01, 3.0094e+00, -4.5802e+00, 3.3046e+00, -8.9853e-01),
    8: (-1.2737, 2.8934e-01, -8.3901e-01, 8.832e-01, -6.7009e-01, 2.6739e-01, -5.4179e-02, 1.1803e-02),
    9: (5.0, 1.3449e-01, -2.3056e-01, 1.3261e-01, -5.5965e-02, 1.9921e-02, -4.375e-03, 3.7616e-04),
    10: (-3.2135, -3.7007e-01, 2.5417e-01, -1.0161e-01, 2.6057e-02, -4.1751e-03, 3.7847e-04, -1.4742e-05),
    11: (-4.9569, -1.8318e-01, 1.1009e-01, -5.4713e-02, 1.7633e-02, -3.3634e-03, 3.4182e-04, -1.414e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
