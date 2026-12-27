"""US8477435B2/example-5: miniature camera lens, 4 elements, 4.694 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.694 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.463, 0.6624, (1.5247, 56.2)),
    (9.018, 0.1, None),
    (3.158, 0.384, (1.6142, 26)),
    (1.605, 0.554, None),  # 5
    (-3.029, 0.3998, (1.6142, 26)),
    (-2.987, 0.05, None),
    (20.341, 1.4069, (1.5247, 56.2)),
    (-100.001, 0.2, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 1.3279, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.306906, -1.485998e-02, 1.151919e-02, -2.442641e-02, 0.0, 0.0, 0.0, 0.0),
    3: (-716.0359, -6.033441e-02, 2.895241e-02, -8.510955e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-60.28629, -6.61494e-02, -3.122196e-02, 6.24392e-02, 0.0, 0.0, 0.0, 0.0),
    5: (0.0252558, -1.556932e-01, 3.067661e-01, -7.669839e-01, 1.967142e+00, -3.33253e+00, 3.177894e+00, -1.19158e+00),
    6: (0.0, -3.124156e-02, 8.980145e-02, -6.401821e-02, 4.144297e-01, -1.852801e+00, 2.585897e+00, -1.238748e+00),
    7: (-7.531006, -1.101156e-01, 2.355281e-01, -1.876796e-01, 9.394495e-02, -1.6381e-02, -1.206296e-02, 4.63025e-03),
    8: (0.0, -9.467843e-02, 6.561382e-02, -1.054401e-02, -4.397847e-03, 2.067682e-03, -3.350817e-04, 2.265124e-05),
    9: (0.0, -1.426804e-02, -1.929451e-02, 7.233309e-03, -3.950894e-05, -7.622066e-04, 1.968331e-04, -1.538948e-05),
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
