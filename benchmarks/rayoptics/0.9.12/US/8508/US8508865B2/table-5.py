"""US8508865B2/table-5: miniature camera lens, 4 elements, 3.548 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.548 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.622, 0.657, (1.544, 56.1)),
    (-5.899, 0.06, None),
    (42.323, 0.33, (1.64, 23.4)),
    (2.351, 0.75, None),  # 5
    (-2.312, 0.605, (1.544, 56.1)),
    (-0.847, 0.099, None),
    (3.569, 0.406, (1.544, 56.1)),
    (0.858, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8613, 2.8158e-03, -4.3287e-04, -3.2208e-02, -1.3428e-02, 0.0),
    3: (-204.23, -5.1127e-02, -1.1561e-01, 1.9288e-01, -7.1225e-02, 0.0),
    4: (0.0, 8.2588e-02, -3.1616e-01, 5.0718e-01, -1.7875e-01, 0.0),
    5: (4.5761, 2.6619e-02, -1.3618e-01, 1.6316e-01, -4.2345e-02, 0.0),
    6: (-1.0772, 2.315e-02, -1.2204e-01, 1.1094e-01, -7.5557e-02, 2.5327e-02),
    7: (-3.9563, -1.2785e-01, 3.0552e-02, -4.5331e-03, 1.9723e-02, -4.9585e-03),
    8: (0.55583, -2.0862e-01, 6.7544e-02, 5.9718e-03, -8.0847e-03, 1.2461e-03),
    9: (-6.1695, -1.2704e-01, 5.1197e-02, -1.6854e-02, 3.4207e-03, -3.4154e-04),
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
