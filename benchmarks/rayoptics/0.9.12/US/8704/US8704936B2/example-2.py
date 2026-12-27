"""US8704936B2/example-2: miniature camera lens, 4 elements, 3.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.502, 0.55, (1.53463, 56.22)),
    (-6.561, 0.05, None),
    (-571.855, 0.28, (1.61417, 25.64)),
    (2.238, 0.66, None),  # 5
    (-2.506, 0.56, (1.53463, 56.22)),
    (-1.112, 0.4, None),
    (-15.131, 0.66, (1.53463, 56.22)),
    (1.757, 0.37, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11, -1.93085e-02, 1.55368e-01, -5.47918e-01, 7.77198e-01, -3.9217e-01, 7.8806e-02, -1.93827e-01),
    3: (-115.631, 3.15744e-01, -9.37683e-01, 7.53501e-01, 1.08033e+00, -9.33963e-01, -5.17483e-01, -8.31978e-01),
    4: (0.0, 4.17787e-01, -1.02008e+00, 2.76335e-01, 2.27888e+00, 1.84807e-01, -6.35248e+00, 4.32215e+00),
    5: (-0.484, 1.70593e-01, -1.72968e-01, -4.17115e-01, 1.20098e+00, 6.84735e-01, -2.78248e+00, 1.43567e+00),
    6: (-9.209, -5.62412e-02, 2.84353e-02, -9.90392e-02, 1.11819e-01, -2.73219e-02, 0.0, 0.0),
    7: (-4.082, -1.82329e-01, 2.15072e-01, -2.62143e-01, 1.90248e-01, -4.57476e-02, 0.0, 0.0),
    8: (-1000.0, -8.31237e-02, -5.75539e-03, 2.09312e-02, -6.87169e-03, 9.501e-04, -5.08576e-05, 0.0),
    9: (-7.016, -7.74929e-02, 2.46838e-02, -6.9888e-03, 1.11746e-03, -9.68984e-05, 4.14504e-06, 0.0),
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
