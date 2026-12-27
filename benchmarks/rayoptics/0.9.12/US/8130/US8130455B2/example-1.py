"""US8130455B2/example-1: miniature camera lens, 4 elements, 5.64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.64 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (2.382, 1.19, (1.5447, 56.2)),
    (96.254, 0.05, None),
    (4.556, 0.4, (1.632, 23.4)),
    (2.262, 1.12, None),  # 5
    (-10.912, 1.12, (1.5447, 56.2)),
    (-1.535, 0.52, None),
    (-4.671, 0.5, (1.5447, 56.2)),
    (2.38, 0.6, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.917498, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.17727, -1.521e-03, 1.1019e-03, -3.6848e-04, 5.0447e-05, 0.0, 0.0),
    3: (23.707, 1.5978e-02, 9.5396e-03, 1.7697e-03, -1.4449e-03, 0.0, 0.0),
    4: (5.2585, -1.6581e-02, 1.1304e-02, -3.1459e-03, 5.0945e-03, -2.4661e-03, 0.0),
    5: (-1.6756, 3.0202e-03, 8.2746e-03, -7.3739e-03, 9.4336e-03, -3.079e-03, 0.0),
    6: (25.783, 3.6215e-03, 3.3843e-03, -6.1578e-04, 9.2169e-05, 1.5509e-07, 0.0),
    7: (-4.0596, -3.2417e-02, 1.4084e-02, -1.9511e-03, 3.0088e-04, -3.4822e-05, 0.0),
    8: (-1.1045, -2.3174e-02, 8.1874e-03, -4.0379e-04, -1.9184e-04, 3.7065e-05, -2.0832e-06),
    9: (-15.709, -3.0476e-02, 6.126e-03, -8.0434e-04, 5.47e-05, -1.8185e-06, 2.004e-08),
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
