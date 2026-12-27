"""US9671594B2/example-3: camera lens, 9 elements, 37.71 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 37.71 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.9779, 3.0, (1.883, 40.76)),  # 1
    (258.33611, 0.1, None),
    (29.92078, 4.135, (1.755, 52.32)),
    (-609.75609, 1.75, (1.89286, 20.36)),
    (62.70949, 4.253, None),  # 5
    (-78.01548, 0.825, (1.755, 52.32)),
    (16.66677, 5.719, None),
    (0.0, 3.725, None),  # 8: stop
    (59.05594, 3.12, (1.61881, 63.85)),
    (-28.66738, 0.182, None),  # 10
    (-55.4464, 4.231, (1.7725, 49.6)),
    (-12.58094, 0.875, (1.60342, 38.03)),
    (36.54963, 6.876, (1.7725, 49.6)),
    (-36.54963, 5.525, None),
    (-17.38976, 1.35, (1.51633, 64.06)),  # 15
    (-40.56295, 9.316, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.788, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    9: (-1.04748686, 1.9420811e-18, -1.6260164e-04, 2.3250117e-04, -1.6085217e-04, 4.6836802e-05, -2.6857015e-06, -1.2428891e-06, 1.6311463e-07, -3.2701609e-08, 2.1598588e-08, -1.7189943e-09, -1.0528507e-09, 1.8221999e-10, 1.1312345e-11, -4.1240219e-12, 1.0545025e-13, 2.905438e-14, -1.7804473e-15),
    10: (-0.54007933, 1.1842379e-17, -9.3380076e-05, 2.6421332e-04, -2.8399625e-04, 1.4335761e-04, -3.2683765e-05, -1.9633435e-07, 1.6640006e-06, -2.3489074e-07, -2.8093919e-08, 8.643657e-09, 2.8134197e-11, -1.5280705e-10, 6.1642882e-12, 1.4546347e-12, -9.4976464e-14, -5.9678121e-15, 4.8808138e-16),
    15: (-2.6703883, -9.9807375e-18, 1.1193492e-04, 1.7757966e-04, -9.5226683e-05, 1.362279e-05, 2.0095618e-06, -7.5529448e-07, 2.4097342e-08, 1.3886047e-08, -1.4439522e-09, -8.0324917e-11, 2.0151466e-11, -6.3095537e-13, -1.005862e-13, 9.9629019e-15, -5.6946734e-17, -3.4393417e-17, 1.3839733e-18),
    16: (9.635854, -5.9260629e-18, 2.9994874e-04, 3.4229645e-05, -4.0292692e-05, 9.5100563e-06, -4.3220804e-07, -1.9997781e-07, 3.2600777e-08, 5.8047746e-10, -5.9616513e-10, 4.3217369e-11, 3.9792703e-12, -7.0180357e-13, 5.1251512e-15, 4.1710899e-15, -1.6285712e-16, -8.7396834e-18, 4.8452808e-19),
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
