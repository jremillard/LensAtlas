"""US12529867B2/table-1: miniature camera lens, 6 elements, 4.057 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.057 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.817, 0.533, (1.5439, 55.951)),  # 1: stop
    (4.875, 0.057, None),
    (3.131, 0.226, (1.6355, 23.972)),
    (2.338, 0.277, None),
    (5.096, 0.377, (1.535, 55.711)),  # 5
    (-10.005, 0.285, None),
    (-1.925, 0.901, (1.535, 55.711)),
    (-1.397, 0.028, None),
    (17.137, 0.965, (1.6613, 20.373)),
    (4.87, 0.467, None),  # 10
    (-3.903, 0.412, (1.535, 55.711)),
    (8.459, 0.35, None),
    (0.0, 0.21, (1.5168, 64.212)),
    (0.0, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.25, 1.01e-02, -6.23e-03, 1.51e-02, -1.78e-02, -1.05e-03, 1.92e-02, -1.94e-02),
    2: (-190.0, -4.33e-02, 7.97e-02, -1.63e-02, -5.99e-02, -2.77e-02, 1.25e-02, 1.03e-02),
    3: (-65.1, -8.39e-02, 1.77e-01, -7.21e-02, -4.02e-02, -3.37e-02, -7.16e-03, 3.41e-02),
    4: (-23.8, 5.72e-02, 7.33e-03, 2.42e-02, 1.91e-03, -3.17e-02, -2.63e-02, 3.3e-02),
    5: (20.4, -8.21e-02, -3.41e-03, -6.97e-02, 1.58e-02, 3.38e-03, -1.08e-02, 8.73e-03),
    6: (-122.0, -1.51e-02, -1.14e-02, -2.02e-02, -2.48e-04, 6.04e-03, -5.54e-03, 6.17e-03),
    7: (-4.36, 4.75e-04, 3.35e-02, 1.56e-03, -2.62e-03, -8.2e-05, 4.13e-04, -1.93e-04),
    8: (-3.61, -6.35e-02, 2.71e-02, 1.28e-03, 3.01e-04, -3.65e-05, -1.25e-05, -2.11e-05),
    9: (99.5, -4.89e-02, -8.18e-03, 1.8e-03, -2.12e-04, -2.25e-04, -2.86e-05, 1.06e-05),
    10: (-43.8, -1.8e-02, -3.56e-04, 1.21e-04, 5.41e-06, -1.06e-06, -8.17e-08, 1.01e-08),
    11: (-1.34, -2.44e-03, 5.79e-04, 4.6e-05, 1.92e-07, -3.1e-07, -2.43e-08, 2.56e-09),
    12: (-15.2, -2.56e-02, 3.14e-03, -3.37e-04, 1.95e-05, -3.35e-07, -4.89e-08, 4.57e-09),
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
