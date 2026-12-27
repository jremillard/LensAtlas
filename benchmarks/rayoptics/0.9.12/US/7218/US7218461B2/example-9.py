"""US7218461B2/example-9: miniature camera lens, 3 elements, 3.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.46, 0.71, (1.5318, 56)),  # 1
    (3.472, 0.1, None),
    (0.0, 0.91, None),  # 3: stop
    (-2.36, 1.03, (1.5318, 56)),
    (-0.958, 0.75, None),  # 5
    (-0.842, 0.7, (1.583, 30)),
    (-2.995, 0.471695, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.011126, 1.5527e-02, 1.398e-02, 3.7533e-02, -1.887e-02, -4.4812e-02, 7.6654e-02),
    2: (12.392, 2.4891e-02, 1.3928e-02, 6.6054e-02, 4.4858e-03, -6.007e-04, 0.0),
    4: (4.9549, -1.2392e-01, -2.7659e-01, 9.3042e-01, -1.3205e+00, 8.1553e-01, 0.0),
    5: (-2.3886, -2.2914e-01, 9.4712e-02, -4.8381e-02, 2.8331e-03, 1.1489e-02, 0.0),
    6: (-1.5083, 1.0017e-01, -1.5147e-02, 1.1263e-03, -1.2193e-04, 5.931e-05, -2.2168e-05),
    7: (-14.223, -8.7486e-03, 7.4218e-03, -3.8467e-03, 6.1223e-04, 2.3278e-05, -1.0356e-05),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
