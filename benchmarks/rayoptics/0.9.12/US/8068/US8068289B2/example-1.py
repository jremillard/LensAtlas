"""US8068289B2/example-1: camera lens, 11 elements, 25 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 25 / 1.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106.476, 2.8, (1.6968, 55.5)),  # 1
    (34.237, 7.2, None),
    (231.2, 2.3, (1.6968, 55.5)),
    (36.544, 5.48, None),
    (152.788, 5.38, (1.79952, 42.2)),  # 5
    (-73.268, 2.87, None),
    (52.697, 3.5, (1.84666, 23.8)),
    (125.863, 1.7, (1.43875, 95)),
    (25.66, 7.1, None),
    (0.0, 7.48, None),  # 10
    (55.654, 7.3, (1.804, 46.6)),
    (-44.368, 2.0, None),
    (-160.594, 1.48, (1.7552, 27.5)),
    (83.004, 3.13, None),  # 14: stop
    (0.0, 8.68, None),  # 15
    (-17.472, 1.5, (1.84666, 23.8)),
    (42.214, 6.75, (1.603, 65.4)),
    (-26.911, 0.15, None),
    (-160.623, 6.0, (1.43875, 95)),
    (-24.626, 0.15, None),  # 20
    (-273.831, 7.25, (1.73, 26)),
    (-30.409, 40.429413, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 1.29928e-05, 9.54236e-09, -1.36553e-10, 3.48384e-13),
    19: (0.0, 3.56049e-07, -3.33936e-08, 7.24902e-11, -3.40933e-14),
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
