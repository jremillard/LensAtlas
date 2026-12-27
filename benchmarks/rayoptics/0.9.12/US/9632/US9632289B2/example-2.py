"""US9632289B2/example-2: camera lens, 14 elements, 51.53 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 51.53 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (325.1151, 1.26, (1.84666, 23.78)),  # 1
    (25.005, 4.86, (1.59522, 67.74)),
    (-65.8502, 0.1, None),
    (23.7023, 3.94, (1.7433, 49.33)),
    (-477.1992, 1.6, None),  # 5
    (-110.0872, 1.1, (1.73077, 40.5)),
    (19.2308, 2.51, None),
    (-48.4057, 1.09, (1.5168, 64.2)),
    (22.785, 2.29, (1.84666, 23.78)),
    (55.8224, 9.06, None),  # 10
    (67.2447, 2.95, (1.92286, 20.88)),
    (-67.2447, 2.67, None),
    (0.0, 12.78, None),  # 13: stop
    (-32.909, 1.01, (1.74077, 27.79)),
    (32.909, 4.42, (1.59522, 67.74)),  # 15
    (-28.5899, 0.1, None),
    (68.8855, 3.07, (1.618, 63.33)),
    (-68.8855, 1.53, None),
    (37.2563, 3.05, (1.72916, 54.68)),
    (-869.7814, 1.84, None),  # 20
    (-119.8966, 1.0, (1.69895, 30.13)),
    (24.2116, 2.74, None),
    (-51.5043, 1.2, (1.51742, 52.43)),
    (0.0, 1.5, None),
    (285.7313, 2.7, (1.67003, 47.23)),  # 25
    (-67.2064, 1.0, None),
    (0.0, 1.22, (1.5168, 64.2)),
    (0.0, 22.82, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    4: (0.0, -1.9550665e-05, -6.8722473e-07, -3.4216443e-07, -2.0714687e-08, -7.9133616e-10, 7.4199724e-11, 1.6404159e-11, 1.4930815e-12, 1.1480296e-13, -1.4297347e-14, -3.1613586e-15, -1.9504977e-16, 3.5708148e-17),
    6: (0.0, 0.0, 3.8721613e-05, 0.0, -5.6798317e-07, 0.0, 4.3724886e-09, 0.0, -1.60159e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -2.1695965e-05, 3.7014713e-05, -5.305559e-07, -2.7047951e-07, -2.9885209e-08, -8.6843351e-10, 7.1600167e-11, 6.3709072e-11, 6.4510163e-12, -3.0394797e-13, -9.3751903e-14, -1.3885646e-14, 1.7160695e-15),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
