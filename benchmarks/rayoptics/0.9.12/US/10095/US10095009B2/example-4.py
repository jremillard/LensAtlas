"""US10095009B2/example-4: camera lens, 14 elements, 56.68 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 56.68 / 3.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.3712, 4.3, (1.6516, 58.55)),  # 1
    (0.0, 0.1, None),
    (101.4983, 1.71, (1.60342, 38.03)),
    (39.7747, 7.1, (1.497, 81.54)),
    (486.9366, 13.028, None),  # 5
    (-300.8962, 0.849, (1.7859, 44.2)),
    (19.1063, 2.35, (1.92286, 20.88)),
    (39.7031, 2.25, None),
    (-41.8883, 0.8, (1.883, 40.76)),
    (-2224.2981, 16.834, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (30.8848, 3.2, (1.72777, 40.33)),
    (120.0291, 6.525, None),
    (47.8237, 5.75, (1.43387, 95.2)),
    (-25.9999, 0.3, None),  # 15
    (35.5584, 1.0, (1.84666, 23.78)),
    (18.7906, 6.405, None),
    (28.262, 3.91, (1.757, 47.82)),
    (-39.389, 0.85, (1.801, 34.97)),
    (116.4153, 13.274, None),  # 20
    (0.0, 3.471, (1.92286, 18.9)),
    (-66.4719, 1.0, (1.6968, 55.53)),
    (26.5775, 7.425, None),
    (0.0, 4.0, (1.48749, 70.23)),
    (-63.0439, 18.923, None),  # 25
    (0.0, 0.59, (1.54763, 54.98)),
    (0.0, 0.81, None),
    (0.0, 1.45, (1.54763, 54.98)),
    (0.0, 0.5, None),
    (0.0, 0.7, (1.49784, 54.98)),  # 30
    (0.0, 1.126, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    12: (0.0, -1.6440506e-05, 5.0367616e-06, -3.961175e-06, 4.3794978e-07, -1.7425799e-08, -1.1999814e-09, 9.676761e-11, -5.6498891e-12),
    13: (0.0, -5.4776968e-06, 1.479744e-05, -3.3004011e-07, -2.6623016e-07, 4.3347529e-08, -3.9578833e-10, -3.4714288e-10, 1.4083276e-11),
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
