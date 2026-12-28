"""US9442277B1/embodiment-3: wide-angle lens, 7 elements, 2.603 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.603 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.802, 0.728, (1.957, 13.8)),  # 1
    (4.912, 1.533, None),
    (5.221, 0.743, (1.695, 49.1)),
    (2.238, 2.852, None),
    (-65.14, 2.8, (1.877, 17.4)),  # 5
    (-6.669, 2.893, None),
    (0.0, 0.1, None),  # 7: stop
    (13.11, 1.0, (1.758, 29.3)),
    (-9.128, 1.311, None),
    (-18.048, 0.7, (1.873, 15)),  # 10
    (3.65, 2.397, (1.625, 59.3)),
    (-9.113, 0.1, None),
    (6.694, 2.759, (1.487, 70.4)),
    (-65.342, 1.527, None),
    (0.0, 0.5, (1.517, 64.2)),  # 15
    (0.0, 1.076, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.6091, -1.471e-03, -1.55e-04, 4.564e-06, -1.5234e-08, 1.5888e-09, 0.0, 0.0),
    4: (-0.71276, -8.7625e-04, -4.4837e-04, -6.1467e-06, -2.1757e-06, 1.6854e-07, 0.0, 0.0),
    5: (109.92, -9.5594e-04, -8.1392e-06, -8.9345e-06, -3.0498e-07, 2.1511e-09, 0.0, 0.0),
    6: (-0.6374, -2.6332e-04, -5.6309e-05, 6.462e-07, -5.084e-08, 1.4625e-10, 0.0, 0.0),
    13: (-2.3443, 1.1968e-04, -4.0779e-05, -2.7012e-06, 2.6345e-07, 4.7623e-09, 1.021e-10, -1.8913e-12),
    14: (5.0867, 1.2028e-03, -1.1506e-04, -6.4554e-06, 4.4044e-07, -4.885e-11, 4.8662e-11, 8.4777e-12),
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
