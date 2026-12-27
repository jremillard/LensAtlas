"""US8625208B2/example-3: miniature camera lens, 5 elements, 4.37 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.37 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.31, None),  # 1: stop
    (1.582, 0.71, (1.53368, 55.9)),
    (-14.734, 0.03, None),
    (9.403, 0.34, (1.6142, 25.59)),
    (1.809, 0.55, None),  # 5
    (-35.816, 0.55, (1.54455, 55.96)),
    (-5.163, 0.28, None),
    (-3.994, 0.58, (1.54455, 55.96)),
    (-1.168, 0.49, None),
    (-1.0, 0.34, (1.53368, 55.9)),  # 10
    (-9.685, 0.31, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.253, 7.90191e-03, -1.2456e-02, 3.07739e-02, 0.0, 0.0, 0.0),
    3: (-571.08, 6.24043e-02, -4.81337e-02, 7.566e-02, 0.0, 0.0, 0.0),
    4: (-191.722, 2.11486e-02, -8.74044e-02, 9.5313e-02, -4.43688e-02, 0.0, 0.0),
    5: (1.395, -7.94063e-02, 4.11414e-02, -5.08455e-02, 2.81381e-02, 0.0, 0.0),
    6: (0.0, -1.93547e-02, -2.80371e-02, 4.12299e-02, -8.41747e-03, 0.0, 0.0),
    7: (-3.638, 1.21548e-02, -5.72345e-02, -1.54447e-02, 1.81783e-02, 0.0, 0.0),
    8: (1.119, -5.92396e-02, 9.68108e-02, -1.06343e-01, 3.51129e-02, -2.24308e-03, 0.0),
    9: (-0.577, 1.81164e-02, 7.11401e-02, -1.79679e-02, 2.28202e-03, 8.1281e-05, 0.0),
    10: (-1.706, 4.73943e-02, -8.21518e-03, 8.52622e-04, 1.30597e-04, -1.79516e-05, -3.82657e-06),
    11: (-585.788, -2.20897e-02, 2.54385e-03, -8.2371e-04, 3.3588e-05, 1.05741e-05, -1.46047e-06),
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
