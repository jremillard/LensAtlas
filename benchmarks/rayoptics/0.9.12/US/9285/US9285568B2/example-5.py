"""US9285568B2/example-5: miniature camera lens, 6 elements, 3.706 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.706 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.549, 0.362, (1.5346, 56.27)),  # 1: stop
    (-14.091, 0.068, None),
    (-4.787, 0.32, (1.5346, 56.27)),
    (-7.059, 0.197, None),
    (-4.058, 0.325, (1.6349, 23.89)),  # 5
    (114.828, 0.372, None),
    (-5.338, 0.4, (1.6349, 23.89)),
    (-14.15, 0.22, None),
    (4.292, 0.533, (1.5346, 56.27)),
    (-2.154, 0.488, None),  # 10
    (-4.654, 0.41, (1.5346, 56.27)),
    (2.079, 0.21, None),
    (0.0, 0.1, (1.5168, 64.19)),
    (0.0, 0.539, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.316839, 0.0, -1.89575e-02, 0.0, 4.13503e-02, 0.0, -1.79564e-01, 0.0, 2.63741e-01, 0.0, -1.78089e-01),
    4: (0.0, 0.0, -7.99584e-02, 0.0, 2.58161e-02, 0.0, -1.27733e-01, 0.0, 1.98534e-01, 0.0, -1.39431e-01),
    5: (13.014, 3.41011e-03, -6.24877e-03, -1.94269e-01, 7.2276e-01, -1.37208e+00, 1.38845e+00, -5.69225e-01, 4.17275e-02, 0.0, 0.0),
    6: (0.0, -2.51621e-03, 5.94276e-02, 8.43513e-03, -4.05439e-03, 2.80757e-02, 3.2334e-02, -1.29356e-01, 1.06112e-01, 0.0, 0.0),
    7: (23.746, 3.96524e-03, -3.6999e-02, -3.3937e-02, 9.9358e-02, 5.76141e-02, -2.9289e-01, 2.50461e-01, -7.09019e-02, 0.0, 0.0),
    8: (0.0, 3.91247e-03, -2.13266e-01, 1.44862e-01, -4.02314e-02, -2.71531e-02, 2.51797e-02, 1.126e-02, -8.83759e-03, 0.0, 0.0),
    9: (0.0, -2.32041e-02, -1.22432e-01, 1.20907e-01, -6.52192e-02, -1.39564e-02, 8.5218e-03, 1.32291e-02, -2.35691e-03, -2.60038e-03, 4.7498e-04),
    10: (0.0, -4.4602e-02, 1.61603e-01, -9.10992e-03, -3.71443e-02, -3.71645e-03, 3.986e-03, 2.56531e-03, 7.06439e-04, -2.26071e-04, -2.37064e-04),
    11: (-0.689277, -1.13167e-01, 5.92034e-02, 8.74854e-03, -4.73814e-04, -1.27339e-03, -1.60953e-04, 2.45139e-06, 1.75406e-05, 0.0, 0.0),
    12: (-72.6036, 3.11514e-01, -4.89154e-01, 2.93909e-01, -6.06625e-02, -1.15245e-02, 4.24793e-03, 9.57385e-04, -3.06324e-04, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
