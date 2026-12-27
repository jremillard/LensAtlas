"""US8755132B2/example-1: camera lens, 6 elements, 17.3 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 17.3 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.585, 0.932, (1.48749, 70.23)),  # 1
    (9.004, 2.478, None),
    (18.088, 3.046, (1.834, 37.16)),
    (-18.088, 0.804, (1.57501, 41.5)),
    (47.964, 1.841, None),  # 5
    (0.0, 4.212, None),  # 6: stop
    (-10.211, 0.752, (1.75211, 25.05)),
    (35.401, 4.899, (1.72916, 54.68)),
    (-10.81, 0.15, None),
    (44.588, 3.0, (1.8061, 40.88)),  # 10
    (-51.256, 17.229, None),
    (0.0, 4.082, (1.51633, 64.14)),
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-13.0866, -4.046e-06, 9.8902e-08, 1.4424e-11),
    11: (-8.3127, -6.2139e-06, 8.9444e-08, 5.679e-10),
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
