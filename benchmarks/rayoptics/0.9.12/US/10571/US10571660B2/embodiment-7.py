"""US10571660B2/embodiment-7: miniature camera lens, 5 elements, 2.24 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.24 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.046, None),  # 1: stop
    (1.67, 0.382, (1.545, 56)),
    (9.04, 0.196, None),
    (18.676, 0.468, (1.544, 55.9)),
    (-1.78, 0.187, None),  # 5
    (-0.525, 0.373, (1.584, 28.2)),
    (-0.757, 0.03, None),
    (1.586, 0.254, (1.607, 26.6)),
    (0.401, 0.03, None),
    (0.378, 0.563, (1.544, 55.9)),  # 10
    (1.65, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.95993, -5.3312e-02, -1.7455e+00, 1.4733e+01, -7.0949e+01, 1.2736e+02, 6.2522e+01, -3.4963e+02),
    3: (0.0, -3.8305e-01, 5.3339e-01, -1.1722e+01, 7.1813e+01, -2.6681e+02, 5.2901e+02, -4.2758e+02),
    4: (-1.0, -5.1296e-01, 2.1381e+00, -2.9188e+01, 1.6882e+02, -5.8345e+02, 1.0364e+03, -7.1773e+02),
    5: (-12.605, -1.2008e+00, 2.6418e+00, -1.0682e+01, 1.8832e+01, -1.2935e+01, 2.8791e+00, 6.4235e-02),
    6: (-2.2256, -2.2319e+00, 8.3278e+00, -1.955e+01, 2.8116e+01, -2.0601e+01, 6.8908e+00, -8.253e-01),
    7: (-2.0735, -5.6109e-01, 1.1288e+00, 4.0166e-01, -1.5227e+00, -7.3678e-01, 2.3079e+00, -9.0283e-01),
    8: (-2.1461, -4.0335e-01, 5.0722e-01, -6.8982e-01, 6.2387e-01, -3.692e-01, 1.1238e-01, -1.3129e-02),
    9: (-6.4023, -1.5489e-01, 1.0955e-01, -9.3464e-02, 3.5783e-02, -1.9434e-03, -1.6255e-03, 2.3661e-04),
    10: (-5.7495, -1.6039e-01, 1.7704e-01, -2.4331e-01, 1.6407e-01, -5.4629e-02, 8.9024e-03, -5.6951e-04),
    11: (-10.065, -2.1855e-02, -2.1452e-02, -2.6094e-03, 9.5755e-03, -4.3287e-03, 7.5756e-04, -4.601e-05),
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
