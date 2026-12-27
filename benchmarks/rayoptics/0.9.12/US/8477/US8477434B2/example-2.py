"""US8477434B2/example-2: miniature camera lens, 4 elements, 4.598 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.598 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.96, 0.8, (1.5247, 56.2)),
    (-3.14, 0.08, None),
    (190.0, 0.3, (1.6142, 26)),
    (1.83, 1.27, None),  # 5
    (-2.71, 0.45, (1.585, 29)),
    (-2.58, 0.05, None),
    (0.937, 0.45, (1.5247, 56.2)),
    (0.845, 0.7, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 0.8828, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.523272, -3.674821e-02, -5.362241e-02, 2.784044e-02, -4.372975e-02, 0.0, 0.0, 0.0),
    3: (-30.27857, -7.891662e-02, -3.452228e-02, 8.05661e-02, -5.732529e-02, 0.0, 0.0, 0.0),
    4: (-9972116000000000000000000000000000000000.0, -5.972871e-02, -1.85456e-02, 1.097227e-01, -1.673134e-02, -4.21046e-02, 8.864766e-03, 0.0),
    5: (-7.325117, 4.277749e-02, 1.01459e-02, 2.544319e-02, -6.958692e-02, 1.667694e-01, -1.092939e-01, 0.0),
    6: (-74.44598, 6.562546e-02, -5.667216e-02, -1.987852e-03, -1.433377e-03, -4.663016e-05, 2.676482e-03, -1.17227e-03),
    7: (0.7784563, 9.590598e-02, -3.538124e-02, -1.066958e-02, 2.360861e-03, 1.114033e-03, 7.983932e-05, -1.405408e-04),
    8: (-3.924204, -8.876516e-02, 2.091896e-03, 3.54633e-03, -1.020165e-04, -4.365898e-05, -1.324021e-05, 2.262549e-06),
    9: (-2.96757, -1.026086e-01, 2.583143e-02, -3.530498e-03, 4.411777e-06, 4.450544e-05, -1.563105e-06, -1.917588e-07),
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
