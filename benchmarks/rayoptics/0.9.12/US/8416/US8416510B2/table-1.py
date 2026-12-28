"""US8416510B2/table-1: wide-angle lens, 5 elements, 1.851 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.851 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.406, 0.6, (1.835, 43)),  # 1
    (2.35, 2.3, None),
    (-9.641, 3.5, (1.56116, 56)),
    (-3.702, 0.2, None),
    (0.0, 0.3, None),  # 5: stop
    (4.218, 1.0, (1.53116, 56)),
    (-9.297, 0.1, None),
    (8.785, 1.8, (1.618, 63.4)),
    (-1.809, 0.6, (1.84666, 23.8)),
    (-7.761, 0.7, None),  # 10
    (0.0, 0.7, (1.51633, 64.1)),
    (0.0, 1.3775, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -1.573655e-02, -7.165392e-04),
    4: (-6.959594, -1.041797e-02, 1.084409e-03),
    6: (0.0, 1.572407e-02, -1.053072e-03),
    7: (-18.50646, 5.272065e-03, 1.655956e-04),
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
