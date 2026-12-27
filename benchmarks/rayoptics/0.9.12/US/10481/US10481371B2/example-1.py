"""US10481371B2/example-1: wide-angle lens, 14 elements, 23.69 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 23.69 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.647, 1.74, (1.6968, 55.53)),  # 1
    (18.8736, 4.7514, None),
    (29.0985, 2.02, (1.58313, 59.38)),
    (14.3847, 9.0566, None),
    (332.1847, 1.64, (1.497, 81.59)),  # 5
    (20.9717, 0.7957, None),
    (25.2743, 10.78, (1.65412, 39.73)),
    (-18.408, 2.34, (1.84666, 23.78)),
    (-131.6846, 6.348, None),
    (-112.5732, 3.35, (2.00069, 25.43)),  # 10
    (-33.8019, 8.5118, None),
    (0.0, 7.4861, None),  # 12: stop
    (76.3971, 2.25, (1.54072, 47.23)),
    (31.4569, 0.3603, None),
    (29.9647, 8.6, (1.43875, 94.66)),  # 15
    (-16.036, 1.58, (1.762, 40.1)),
    (-22.0807, 3.9687, None),
    (-120.8019, 4.08, (1.80625, 40.91)),
    (-40.3005, 1.1655, None),
    (0.0, 1.8, (1.72047, 34.71)),  # 20
    (22.732, 6.11, (1.497, 81.59)),
    (64.9909, 2.518, None),
    (-173.3789, 1.4, (1.60342, 38.03)),
    (91.72, 3.4827, None),
    (77.795, 7.51, (1.53775, 74.7)),  # 25
    (-77.795, 20.2074, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.014411, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    3: (1.3870981, 1.3164601e-05, 3.7489399e-05, -9.0886271e-06, 6.9230821e-07, 1.2051507e-08, -3.0922057e-09, -1.8716276e-10, 3.2360551e-11, -2.7750763e-13, -1.0746371e-13, 4.4146963e-15, 1.3699526e-18, -1.8537021e-18),
    4: (-0.15178905, 6.7671516e-05, -8.6018398e-06, 1.3169953e-05, -5.4639754e-06, 9.884111e-07, -9.3642276e-08, 5.358847e-09, -3.7242141e-10, 3.8140685e-11, -2.1958768e-12, 1.9430076e-14, 2.9974805e-15, -8.732049e-17),
    18: (2.1749483, -2.0241709e-05, 1.0107437e-05, -6.5813373e-06, 1.7046433e-06, -2.1892518e-07, 1.1207529e-08, 4.5982414e-10, -1.0981936e-10, 1.1286182e-11, -1.1325544e-12, 8.407121e-14, -3.3942895e-15, 5.5092813e-17),
    19: (-5.987165, -1.6116072e-05, -1.5085955e-06, 2.0396242e-06, -1.2725118e-06, 3.5828518e-07, -5.203591e-08, 3.4286943e-09, 4.475237e-11, -2.3342677e-11, 1.4508103e-12, -2.4220469e-14, -8.0819177e-16, 2.7188905e-17),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
