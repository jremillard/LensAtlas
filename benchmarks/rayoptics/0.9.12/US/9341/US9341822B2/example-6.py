"""US9341822B2/example-6: miniature camera lens, 6 elements, 4.59 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.59 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.394, 0.324, (1.5346, 56.1)),  # 1
    (2.506, 0.078, None),  # 2: stop
    (2.498, 0.778, (1.5346, 56.1)),
    (-4.033, 0.03, None),
    (9.929, 0.25, (1.6355, 24)),  # 5
    (2.749, 0.751, None),
    (-1.844, 0.401, (1.5346, 56.1)),
    (-1.669, 0.232, None),
    (2.58, 0.688, (1.6142, 26)),
    (2.218, 0.581, None),  # 10
    (-2.659, 0.49, (1.5346, 56.1)),
    (-4.576, 0.04, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.646, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.447e-02, 2.499e-03, -7.205e-02, 4.892e-02, -5.711e-04, -1.577e-02, 5.19e-03),
    2: (0.0, -6.909e-02, -9.439e-02, -1.939e-02, 2.926e-02, 5.104e-02, -5.806e-02, 1.51e-02),
    3: (0.0, 2.859e-02, -5.882e-02, 3.748e-03, 1.056e-02, 1.872e-02, -1.482e-02, -1.925e-03),
    4: (0.0, 8.676e-03, -2.236e-03, 5.505e-03, -1.88e-02, 3.832e-03, -7.443e-04, -4.898e-04),
    5: (0.0, -1.455e-01, 2.401e-02, -6.875e-03, 5.477e-04, 1.407e-02, -8.432e-03, 1.879e-03),
    6: (0.0, -1.253e-01, 2.536e-02, 1.986e-03, -3.142e-04, -7.558e-03, 7.643e-03, -1.722e-03),
    7: (0.0, 1.443e-01, -1.142e-01, 8.684e-02, -7.662e-02, 4.838e-02, -2.309e-02, 4.006e-03),
    8: (0.0, 3.238e-02, 2.005e-02, -4.774e-03, 3.102e-03, -5.191e-03, 2.182e-03, 1.113e-04),
    9: (0.0, -1.806e-01, 3.29e-02, 2.012e-03, -8.917e-03, 1.206e-03, 2.038e-04, -2.055e-05),
    10: (0.0, -1.786e-01, 4.41e-02, -1.25e-02, 1.273e-03, 2.399e-04, -7.472e-05, 5.332e-06),
    11: (0.0, -1.867e-02, 1.627e-02, -2.858e-03, 4.966e-04, -7.39e-05, 2.9e-06, 2.802e-07),
    12: (0.0, -1.489e-02, 2.173e-02, -5.825e-03, 5.278e-04, 2.004e-05, -6.555e-06, 3.081e-07),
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
