"""US8976466B2/example-3: miniature camera lens, 5 elements, 5.11 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.11 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.21, None),  # 1: stop
    (2.467, 0.76, (1.53463, 56.22)),
    (-18.189, 0.14, None),
    (7.242, 0.31, (1.61417, 25.64)),
    (2.179, 0.47, None),  # 5
    (5.215, 0.6, (1.53463, 56.22)),
    (26.025, 0.82, None),
    (-2.81, 0.69, (1.53463, 56.22)),
    (-1.305, 0.24, None),
    (7.73, 0.89, (1.53463, 56.22)),  # 10
    (1.519, 0.86, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.815, 5.45292e-03, 1.4472e-03, 6.89583e-05, -5.42168e-04, 0.0, 0.0),
    3: (-93.607, -6.37568e-03, 2.95462e-02, -2.3296e-02, 4.92034e-03, 0.0, 0.0),
    4: (-116.116, -3.87946e-02, 6.99601e-02, -4.86438e-02, 1.09437e-02, 0.0, 0.0),
    5: (-8.295, 1.93077e-03, 4.17066e-02, -2.63609e-02, 5.54659e-03, 0.0, 0.0),
    6: (-45.445, 1.22938e-02, -1.94574e-02, 9.77219e-03, -1.49434e-03, 0.0, 0.0),
    7: (-661.852, -4.7002e-03, -2.6008e-03, -2.84935e-03, 8.45016e-04, 0.0, 0.0),
    8: (0.054, -7.5081e-03, 8.58817e-03, -1.65161e-03, -2.51153e-04, -3.83267e-05, 0.0),
    9: (-1.883, -8.16929e-03, -3.29436e-03, 3.2714e-03, -4.47868e-04, -4.63228e-06, 0.0),
    10: (-232.895, -1.64616e-02, 1.62192e-03, 5.08558e-05, -1.64509e-05, -3.29742e-07, 6.89537e-08),
    11: (-6.364, -1.93238e-02, 2.69864e-03, -3.00378e-04, 1.63198e-05, -3.42117e-07, -7.20261e-09),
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
