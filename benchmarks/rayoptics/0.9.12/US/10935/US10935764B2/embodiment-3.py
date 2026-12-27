"""US10935764B2/embodiment-3: miniature camera lens, 6 elements, 4.114 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.114 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.991, 0.44, (1.5449, 55.93)),
    (7.35, 0.035, None),
    (4.057, 0.29, (1.9229, 18.9)),
    (3.276, 0.382, None),  # 5
    (-4.549, 0.22, (1.6713, 19.24)),
    (-32.826, 0.036, None),
    (8.399, 0.574, (1.5352, 56.09)),
    (-5.945, 0.731, None),
    (8.442, 0.675, (1.5352, 56.09)),  # 10
    (-2.21, 0.793, None),
    (-1.896, 0.23, (1.713, 53.87)),
    (6.584, 0.115, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.21221, 9.4342e-03, 1.0623e-02, -2.3677e-02, 1.9546e-02, -2.8426e-03, -6.2988e-03, 3.506e-03),
    3: (-139.16, -5.2139e-03, -8.2409e-03, 1.7046e-02, 5.468e-03, -2.5878e-03, 2.0781e-03, 9.5896e-04),
    4: (-11.033, -2.4471e-02, 1.2469e-02, 1.2509e-02, 4.7338e-03, 2.9208e-03, -1.7142e-03, 4.4822e-03),
    5: (5.1177, -3.7508e-02, -1.6926e-02, 2.5872e-03, -5.0153e-04, -4.4679e-03, -9.4889e-03, 9.756e-03),
    6: (12.627, -1.5385e-02, -6.8074e-02, 1.6074e-03, 1.1445e-02, -4.1369e-02, -4.4489e-02, 4.8445e-02),
    7: (702.06, -6.6311e-02, 3.0036e-02, 8.9629e-03, -1.6957e-02, 7.1575e-03, -1.7545e-03, 2.0878e-03),
    8: (-169.11, -1.0347e-01, 5.7069e-02, -1.4444e-03, -3.7673e-03, -4.1557e-04, 3.7494e-04, 1.3885e-04),
    9: (-0.31008, -7.8297e-02, 5.0336e-04, -1.9932e-03, 1.1834e-03, -3.0809e-04, 3.5085e-04, 3.124e-04),
    10: (-72.344, -2.1768e-02, 4.5853e-03, -2.8746e-03, 3.2458e-04, -3.9633e-05, -5.328e-06, 2.6888e-06),
    11: (-0.37356, 2.8765e-02, 4.9999e-03, -1.8282e-03, 2.4143e-04, -3.6209e-06, -2.1435e-07, -1.1305e-07),
    12: (-3.8772, -3.8895e-02, 7.6139e-03, 1.1372e-04, -6.5318e-05, -7.7701e-06, 1.5888e-06, -6.1797e-08),
    13: (3.143, -3.528e-02, 4.1628e-03, -3.2102e-04, 7.8129e-06, -3.959e-06, 7.2384e-07, -3.5774e-08),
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
