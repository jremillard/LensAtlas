"""US8755132B2/example-3: camera lens, 6 elements, 14.28 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 14.28 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.125, 1.163, (1.48749, 70.23)),  # 1
    (8.645, 8.712, None),
    (28.299, 2.849, (1.834, 37.16)),
    (-12.755, 0.646, (1.60342, 38.03)),
    (3198.434, 1.28, None),  # 5
    (0.0, 5.653, None),  # 6: stop
    (-11.281, 0.814, (1.75211, 25.05)),
    (28.071, 4.847, (1.72916, 54.68)),
    (-12.025, 0.15, None),
    (53.589, 2.201, (1.85135, 40.1)),  # 10
    (-50.041, 15.424, None),
    (0.0, 4.082, (1.51633, 64.14)),
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-17.806, -2.4032e-05, -5.2713e-07, 7.6589e-09),
    11: (-5.5958, -9.0088e-06, -5.2842e-07, 7.8952e-09),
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
