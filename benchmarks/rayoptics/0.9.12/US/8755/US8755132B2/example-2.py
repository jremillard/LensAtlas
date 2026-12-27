"""US8755132B2/example-2: camera lens, 6 elements, 20.38 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 20.38 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (525.076, 0.821, (1.48749, 70.23)),  # 1
    (10.552, 0.736, None),
    (14.675, 2.914, (1.834, 37.16)),
    (-21.039, 0.675, (1.60342, 38.03)),
    (42.99, 1.55, None),  # 5
    (0.0, 4.299, None),  # 6: stop
    (-8.961, 0.986, (1.75211, 25.05)),
    (58.864, 4.569, (1.72916, 54.68)),
    (-10.914, 0.35, None),
    (46.796, 2.709, (1.8061, 40.88)),  # 10
    (-43.958, 19.237, None),
    (0.0, 4.082, (1.51633, 64.14)),
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-7.9145, 6.2247e-06, 1.9482e-07, 2.0449e-09),
    11: (-5.5456, 3.5673e-06, 1.2038e-07, 3.2051e-09),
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
