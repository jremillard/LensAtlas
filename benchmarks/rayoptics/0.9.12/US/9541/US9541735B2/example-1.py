"""US9541735B2/example-1: miniature camera lens, 4 elements, 0.659 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.659 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.026, 1.381, (1.5438, 55.57)),  # 1
    (5.681, 2.374, None),
    (10.163, 0.481, (1.5438, 55.57)),
    (0.989, 2.547, None),
    (2.217, 1.467, (1.6142, 25.58)),  # 5
    (6.586, 0.445, None),
    (0.0, 0.09, None),  # 7: stop
    (19.927, 0.91, (1.5438, 55.57)),
    (-0.84, 1.576, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.371, -1.376e-03, 3.816e-06, -6.615e-07, 7.62e-08, -3.616e-09, 0.0),
    3: (2.844, 3.348e-03, -4.216e-04, 1.448e-05, -1.493e-07, -2.682e-09, 0.0),
    4: (-1.064, 6.572e-07, -4.427e-03, 8.278e-03, 7.623e-04, 7.365e-05, 0.0),
    5: (1.392, 1.578e-02, 1.346e-03, 1.936e-03, 2.729e-03, -5.264e-04, 0.0),
    6: (48.45, 1.314e-01, 1.502e-01, 4.177e-01, -2.076e+00, 2.321e+00, -1.07e-09),
    8: (-77.3, -1.851e-01, -8.097e-01, -5.157e+00, -4.587e+00, 1.592e+02, -1.104e+01),
    9: (-0.8447, -3.011e-02, -3.166e-02, -1.031e-01, -2.208e-01, -3.834e-01, 0.0),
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
