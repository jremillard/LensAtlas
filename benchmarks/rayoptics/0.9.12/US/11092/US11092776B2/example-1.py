"""US11092776B2/example-1: wide-angle lens, 5 elements, 0.91 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.91 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (11.0833, 1.0, (1.743, 49.22)),
    (2.8975, 2.9725, None),
    (28.0, 0.5, (1.544, 55.86)),
    (1.8, 0.258, None),  # 5
    (5.937, 2.234, (1.661, 20.37)),
    (9.3708, 0.9405, None),
    (0.0, 0.3216, None),  # 8: stop
    (2.1474, 1.8256, (1.593, 67)),
    (-1.8107, 0.05, None),  # 10
    (35.7629, 0.6778, (1.661, 20.37)),
    (15.384, 0.3339, None),
    (0.0, 0.61, (1.517, 64.17)),
    (0.0, 1.2597, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -1.252007e-03, -1.750921e-02, 7.968623e-03, -1.641113e-03, 1.647444e-04, -6.491633e-06),
    5: (-8.296859, 2.245371e-01, -9.348062e-02, 1.135399e-02, 0.0, 0.0, 0.0),
    6: (0.0, 1.090518e-01, 4.251684e-03, -1.501351e-02, 2.756414e-03, -2e-16, 0.0),
    7: (0.0, 1.068062e-01, 6.573617e-04, 2.197422e-02, 0.0, 0.0, 0.0),
    11: (0.0, -3.073312e-02, -1.547005e-01, 1.41918e-01, -9.514866e-02, 0.0, 0.0),
    12: (0.0, 1.514929e-02, -5.967331e-02, 2.155799e-02, -8.351687e-03, 1.537473e-03, 0.0),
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
