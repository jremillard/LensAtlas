"""US12529867B2/embodiment-1: miniature camera lens, 6 elements, 4.038 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.038 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.199, 0.461, (1.5439, 55.951)),  # 1: stop
    (6.078, 0.061, None),
    (2.858, 0.28, (1.6355, 23.972)),
    (2.015, 0.314, None),
    (7.647, 0.653, (1.535, 55.711)),  # 5
    (-10.563, 0.581, None),
    (-5.368, 0.8, (1.535, 55.711)),
    (-1.375, 0.028, None),
    (2.211, 0.349, (1.6613, 20.373)),
    (1.382, 0.76, None),  # 10
    (-2.009, 0.355, (1.535, 55.711)),
    (-208.051, 0.35, None),
    (0.0, 0.21, (1.5168, 64.212)),
    (0.0, 0.226, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.00809, 1.65e-02, -2.96e-03, 3.85e-02, -1.66e-02, -1.14e-02, 1.8e-02, -9.18e-04),
    2: (-239.0, -1.68e-02, 1.24e-01, -4.47e-02, -3.91e-02, 9.73e-03, -5.16e-03, 2.1e-02),
    3: (-39.2, -5.65e-02, 1.14e-01, -8.21e-02, -1.25e-02, -1.22e-02, 4.09e-03, 4.98e-04),
    4: (-10.8, 1.19e-02, 1.77e-02, -6.31e-03, -1.64e-02, -4.13e-03, 5.26e-03, 7.5e-04),
    5: (2.57, -5.88e-02, 3.82e-02, -5.43e-02, 2.43e-02, 1.58e-02, -1.17e-02, 2.05e-03),
    6: (-30.0, -3.47e-02, -1.31e-02, -1.13e-02, 6.03e-03, 5.92e-03, -7.98e-03, 3.07e-03),
    7: (-76.5, -1.2e-02, 3.33e-03, 7.99e-04, -1.99e-03, 4.11e-05, 4.35e-04, -9.22e-05),
    8: (-4.47, -4.72e-02, 2.09e-02, -7.02e-04, 1.7e-04, -8.37e-05, -1.39e-05, 2.15e-06),
    9: (-15.5, -5.96e-02, -6.67e-03, 4.8e-03, -7.24e-04, -7.13e-05, 7.62e-07, 3.82e-06),
    10: (-8.04, -6.34e-02, 8.26e-03, -3.27e-04, -7.66e-05, 6.09e-06, 1.45e-06, -1.34e-07),
    11: (-1.23, 9.07e-03, 1.69e-03, -7.23e-05, -1.18e-05, 1.08e-07, 1e-07, -4.41e-09),
    12: (-92.8, -1.56e-02, 3.69e-03, -5.08e-04, 1.94e-05, 5.2e-07, -3.87e-09, -1.75e-09),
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
