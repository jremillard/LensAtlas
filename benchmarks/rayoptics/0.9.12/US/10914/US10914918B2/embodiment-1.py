"""US10914918B2/embodiment-1: miniature camera lens, 6 elements, 4.304 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.304 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.284, None),  # 1: stop
    (2.028, 0.429, (1.68, 38)),
    (3.407, 0.075, None),
    (5.097, 0.52, (1.711, 55.9)),
    (44.798, 0.045, None),  # 5
    (6.439, 0.248, (1.674, 23.5)),
    (2.616, 0.245, None),
    (10.083, 0.412, (1.524, 55.8)),
    (-10.369, 0.384, None),
    (-3.96, 0.479, (1.708, 21.4)),  # 10
    (-9.134, 0.341, None),
    (1.113, 0.685, (1.532, 55.7)),
    (0.991, 0.591, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.586, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19167, -1.252166e-02, 4.459022e-03, -1.3295997e-02, 1.4261499e-02, -1.0042808e-02, 3.687779e-03, -1.203411e-03),
    3: (3.2258, -2.766136e-02, -4.5381434e-02, 3.9277199e-02, 5.856071e-03, -1.3582853e-02, 3.067688e-03, -1.799456e-03),
    4: (-0.51292, 1.4271317e-02, -3.9841723e-02, 6.508999e-03, 4.4231255e-02, -2.407196e-02, -1.056512e-03, -1.11251e-04),
    5: (1186.5, -1.2890238e-02, 1.1248817e-02, -1.2843314e-01, 7.4607077e-02, 1.4921667e-02, -1.4660561e-02, 3.68924e-04),
    6: (12.185, -1.1917672e-01, 4.155058e-03, -3.623555e-02, -3.1450196e-02, 8.7043661e-02, -3.116046e-02, 8.10292e-05),
    7: (-14.378, -1.4957999e-02, 4.1030165e-02, -1.2642673e-01, 1.9549813e-01, -1.3068356e-01, 3.2422676e-02, 9.75405e-04),
    8: (-79.028, -3.1119173e-02, -9.778751e-03, 7.252838e-02, -5.8033481e-02, -1.564103e-03, 2.6588603e-02, -1.2412889e-02),
    9: (22.648, -2.1270835e-02, -6.5048865e-02, 1.3016854e-01, -9.7232246e-02, 4.152131e-02, -7.356195e-03, -1.37153e-04),
    10: (-36.432, 1.0840344e-01, -2.9196007e-01, 3.9493169e-01, -4.3793548e-01, 3.0511622e-01, -1.1600694e-01, 1.806232e-02),
    11: (-60.196, -1.0222662e-01, 2.0703453e-01, -2.6252627e-01, 1.7470033e-01, -6.5169374e-02, 1.27e-02, -9.85e-04),
    12: (-6.1543, -1.0222662e-01, 2.9166032e-02, -3.485213e-03, 4.0252e-05, 4.68e-05, 2.76e-06, -1.02e-06),
    13: (-4.7031, -1.3208764e-01, 1.6890819e-02, -2.654042e-03, 1.87763e-04, 2.67e-06, -7.99e-07, -2.28e-09),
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
