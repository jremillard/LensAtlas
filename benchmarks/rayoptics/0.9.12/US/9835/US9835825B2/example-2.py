"""US9835825B2/example-2: miniature camera lens, 6 elements, 4.75 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.75 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.897, 0.79, (1.5346, 56.1)),  # 1: stop
    (18.874, 0.033, None),
    (-103.833, 0.239, (1.6355, 23.9)),
    (3.587, 0.187, None),
    (2.985, 0.534, (1.5346, 56.1)),  # 5
    (13.86, 0.4, None),
    (-3.124, 0.467, (1.5346, 56.1)),
    (-3.404, 0.341, None),
    (4.103, 0.903, (1.6355, 23.9)),
    (3.525, 0.271, None),  # 10
    (8.776, 0.566, (1.5346, 56.1)),
    (3.313, 0.15, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.648, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.455e-03, 1.226e-02, -2.2e-02, 7.152e-03, 3.858e-03, -3.661e-03, -7.239e-05),
    2: (0.0, 1.716e-01, -5.004e-01, 5.796e-01, -3.655e-01, 1.016e-01, 1.749e-03, -5.201e-03),
    3: (0.0, 1.674e-01, -4.838e-01, 6.097e-01, -3.534e-01, 5.169e-02, 3.533e-02, -1.2e-02),
    4: (0.0, 1.517e-04, -9.23e-02, 1.697e-01, -8.613e-02, -8.11e-03, 2.114e-02, -4.294e-03),
    5: (0.0, -3.759e-02, -6.562e-02, 6.871e-02, -7.731e-02, 4.946e-02, -1.483e-02, 3.394e-03),
    6: (0.0, 2.933e-03, -1.295e-02, -3.004e-02, 1.605e-02, -9.152e-04, -1.714e-04, 8.926e-04),
    7: (0.0, -2.689e-02, 3.86e-02, -2.248e-02, 1.278e-03, 1.513e-03, 2.827e-03, -1.302e-03),
    8: (0.0, -1.295e-01, 1.149e-01, -6.277e-02, 2.245e-02, 1.752e-04, -2.429e-03, 3.876e-04),
    9: (0.0, -1.489e-01, 6.323e-02, -3.518e-02, 1.043e-02, 6.676e-04, -1.523e-03, 2.84e-04),
    10: (0.0, -6.335e-02, 4.619e-03, 1.332e-04, -1.418e-04, 2.01e-05, 4.305e-07, -1.431e-07),
    11: (0.0, -8.078e-02, 1.36e-02, -1.105e-04, -1.119e-04, 2.576e-07, 8.32e-07, -2.796e-08),
    12: (0.0, -8.3e-02, 1.563e-02, -1.422e-03, 1.002e-05, 4.947e-06, -8.771e-09, -1.861e-08),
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
