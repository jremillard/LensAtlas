"""US10295780B2/example-1: telephoto lens, 16 elements, 78.79 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 78.79 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (119.8423, 5.44, (1.72916, 54.67)),  # 1
    (-119.8423, 0.8, None),
    (59.8966, 5.67, (1.497, 81.54)),
    (-101.2948, 0.71, None),
    (-67.2399, 1.25, (1.62588, 35.7)),  # 5
    (27.2189, 0.8, None),
    (25.2054, 8.7, (1.58313, 59.46)),
    (-75.345, 2.34, None),
    (-115.0082, 1.0, (1.58913, 61.13)),
    (21.8873, 3.2, None),  # 10
    (-168.1721, 0.96, (1.673, 38.15)),
    (22.32, 3.54, (2.00069, 25.46)),
    (95.1317, 20.39, None),
    (0.0, 19.53, None),  # 14: stop
    (75.2429, 3.52, (1.43875, 94.66)),  # 15
    (-48.6919, 0.1, None),
    (51.9815, 4.34, (1.497, 81.54)),
    (-33.69, 1.1, (1.84666, 23.78)),
    (-60.0019, 6.5, None),
    (-94.7357, 2.57, (2.00272, 19.32)),  # 20
    (-33.867, 0.91, (1.697, 48.52)),
    (33.867, 1.56, None),
    (395.2263, 0.9, (1.53775, 74.7)),
    (31.3496, 3.6, None),
    (37.5229, 3.41, (1.95375, 32.32)),  # 25
    (709.7839, 0.1, None),
    (59.0208, 4.9, (1.5168, 64.2)),
    (-43.109, 1.07, (1.95906, 17.47)),
    (-528.8086, 27.42, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 30
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    7: (0.0, -3.4416765e-06, -1.0271248e-08, 7.8474028e-11, -1.3012707e-12, 5.9808897e-15, 1.5649754e-17, -3.3871063e-19, 1.5229577e-21, -2.5292727e-24),
    8: (0.0, -5.6320686e-07, -7.1694496e-09, 5.3448304e-11, -8.255492e-13, 2.069052e-15, 8.6700401e-18, -2.1215378e-20, -2.8133141e-22, 7.4217077e-25),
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
