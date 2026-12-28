"""US7057659B1/example-1: camera lens, 5 elements, 5.56 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.56 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.002, 2.42, (1.84666, 23.78)),  # 1: stop
    (56.971, 0.25, None),
    (8.44, 0.87, (1.48749, 70.21)),
    (2.551, 2.43, None),
    (0.0, 1.0, None),  # 5
    (0.0, 1.2, None),
    (-8.754, 0.8, (1.84666, 23.78)),
    (10.5, 3.77, (1.72916, 54.68)),
    (-5.469, 0.15, None),
    (10.25, 3.33, (1.56384, 60.67)),  # 10
    (-12.678, 2.0, None),
    (0.0, 1.91, (1.51633, 64.14)),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 1.87, None),
    (0.0, 0.75, (1.48749, 70.23)),  # 15
    (0.0, 1.4633, None),
]

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -3.6137e-04, 6.0453e-07),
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
