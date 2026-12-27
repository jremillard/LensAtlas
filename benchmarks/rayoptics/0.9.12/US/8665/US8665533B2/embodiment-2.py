"""US8665533B2/embodiment-2: camera lens, 5 elements, 6.49 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.49 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (116.257, 0.5, (1.517, 52.1)),  # 1
    (4.892, 1.144, None),
    (5.798, 1.411, (1.821, 24.1)),
    (7.251, 10.433, None),
    (0.0, 0.0, None),  # 5: stop
    (3.904, 1.373, (1.768, 49.2)),
    (-18.243, 0.2, None),
    (8.345, 0.654, (1.821, 24.1)),
    (2.807, 4.671, None),
    (300.0, 1.407, (1.883, 40.8)),  # 10
    (-14.64, 2.99, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.724137, -5.379161e-05, -3.00235e-07, -1.78174e-06, 9.753703e-08),
    4: (-8.779591, 2.015009e-03, -1.757522e-04, 6.151275e-06, -6.577599e-08),
    6: (-1.106201, 7.13652e-04, -2.239024e-05, -1.864413e-05, 0.0),
    8: (1.118837, -4.127844e-03, 6.558722e-04, 0.0, 0.0),
    9: (-1.0, 1.414752e-03, 1.215779e-03, -1.505824e-05, 0.0),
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
