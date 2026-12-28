"""US8416510B2/table-2: wide-angle lens, 5 elements, 1.815 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.815 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.614, 0.6, (1.835, 43)),  # 1
    (2.35, 2.3, None),
    (-11.081, 4.0, (1.56116, 56)),
    (-3.897, 0.2, None),
    (0.0, 0.3, None),  # 5: stop
    (4.285, 1.0, (1.53116, 56)),
    (-8.991, 0.1, None),
    (10.117, 1.8, (1.618, 63.4)),
    (-1.796, 0.6, (1.80518, 25.5)),
    (-7.763, 0.7, None),  # 10
    (0.0, 0.7, (1.51633, 64.1)),
    (0.0, 1.2885, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -1.360019e-02, -2.089661e-04),
    4: (-6.959594, -7.918968e-03, 1.356892e-03),
    6: (0.0, 1.507522e-02, -1.598968e-03),
    7: (-14.48742, 4.214448e-03, -2.560995e-04),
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
