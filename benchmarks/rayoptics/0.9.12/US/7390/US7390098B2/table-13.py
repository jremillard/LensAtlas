"""US7390098B2/table-13: camera lens, 11 elements, 7.104 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.104 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.588, 3.5, (1.49015, 57.2)),  # 1: stop
    (26.848, 17.3, None),
    (-551.85, 2.0, (1.713, 53.9)),
    (19.76, 38.0, None),
    (0.0, 20.0, None),  # 5
    (42.88, 3.2, (1.80517, 25.5)),
    (-5270.0, 0.3, None),
    (31.933, 1.5, (1.713, 53.9)),
    (18.141, 10.1, None),
    (21.577, 3.0, (1.64769, 33.8)),  # 10
    (36.52, 5.5, None),
    (0.0, 8.6, None),
    (-91.5, 1.5, (1.834, 33.3)),
    (26.351, 5.5, (1.48749, 70.4)),
    (-44.091, 0.3, None),  # 15
    (112.115, 1.5, (1.80517, 25.5)),
    (24.69, 6.5, (1.5168, 64.2)),
    (-56.75, 0.3, None),
    (34.91, 6.5, (1.497, 81.6)),
    (-46.965, 22.0, None),  # 20
    (65.0, 3.8, (1.834, 33.3)),
    (0.0, 12.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.44121, 8.58356e-06, -6.56373e-10, -2.58456e-12, 3.17977e-15),
    2: (-3.8704, 2.22619e-05, -1.56617e-08, 9.58095e-12, -1.54987e-14),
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
