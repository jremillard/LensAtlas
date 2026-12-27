"""US9939614B2/example-4: miniature camera lens, 6 elements, 4.34 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.34 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.119, 0.693, (1.5346, 56.1)),  # 1
    (2.922, 0.259, None),  # 2: stop
    (6.115, 0.526, (1.5346, 56.1)),
    (-4.838, 0.049, None),
    (29.808, 0.444, (1.6355, 23.9)),  # 5
    (7.157, 0.439, None),
    (-1.586, 0.394, (1.5346, 56.1)),
    (-1.776, 0.049, None),
    (2.273, 0.326, (1.5346, 56.1)),
    (1.945, 0.243, None),  # 10
    (2.919, 1.442, (1.6142, 26)),
    (2.744, 0.25, None),
    (0.0, 0.2, (1.5168, 64.2)),
    (0.0, 0.704, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.403e-03, -7.214e-03, -6.015e-03, 1.512e-02, -2.152e-02, 1.164e-02, -2.353e-03),
    2: (0.0, 6.162e-03, -3.128e-02, -4.67e-03, 7.362e-03, -1.75e-02, -5.933e-02, 7.387e-02),
    3: (0.0, 3.074e-03, 6.74e-02, -3.162e-01, 4.399e-01, -2.449e-01, -4.798e-02, 5.457e-02),
    4: (0.0, -1.2e-03, -1.288e-01, 9.907e-02, -7.458e-02, 4.808e-02, -1.676e-03, -2.982e-02),
    5: (0.0, -5.3e-02, -1.495e-01, 1.371e-01, -9.159e-02, -3.756e-02, 1.309e-01, -8.324e-02),
    6: (0.0, -5.271e-02, -1.06e-02, -2.073e-02, 2.016e-02, -3.924e-03, -5.276e-03, 2.558e-03),
    7: (0.0, 5.926e-02, -1.017e-02, 1.028e-02, 9.421e-03, -6.57e-04, -1.214e-04, -2.892e-04),
    8: (0.0, -2.381e-02, 8.25e-03, 7.47e-03, 4.799e-03, 1.267e-03, -1.239e-04, -3.841e-04),
    9: (0.0, -6.579e-02, -2.423e-02, 9.859e-03, -3.297e-04, -7.23e-04, -7.839e-05, 3.833e-05),
    10: (0.0, -8.158e-02, -1.08e-02, 4.351e-03, -1.257e-03, -8.723e-05, -3.896e-05, 2.306e-06),
    11: (0.0, -1.138e-01, 2.896e-02, -5.443e-03, -4.608e-04, -3.871e-05, 4.778e-05, -5.522e-06),
    12: (0.0, -6.184e-02, 8.621e-03, -1.011e-03, -7.968e-06, 9.849e-06, 1.871e-07, -1.26e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
