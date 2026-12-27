"""US8755132B2/example-4: wide-angle lens, 6 elements, 12.33 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 12.33 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (68.591, 0.899, (1.48749, 70.23)),  # 1
    (6.519, 4.991, None),
    (15.485, 9.013, (1.83481, 42.71)),
    (-7.608, 0.499, (1.62588, 35.7)),
    (-187.959, 1.238, None),  # 5
    (0.0, 4.429, None),  # 6: stop
    (-8.539, 0.754, (1.75211, 25.05)),
    (20.227, 2.288, (1.72916, 54.68)),
    (-35.708, 0.15, None),
    (34.528, 4.653, (1.85135, 40.1)),  # 10
    (-12.199, 10.441, None),
    (0.0, 4.082, (1.51633, 64.14)),
    (0.0, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.1296, -1.0744e-04, 1.5059e-06, -3.9603e-08),
    10: (-30.8806, 6.2454e-07, 2.95e-07, -5.0911e-10),
    11: (-3.974, -1.5444e-04, 1.4347e-06, -1.9333e-09),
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
