"""US9170408B2/example-1: camera lens, 17 elements, 1 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2487.4354, 0.55, (1.84666, 23.78)),  # 1
    (13.3326, 2.59, (1.497, 81.54)),
    (-57.3944, 0.02, None),
    (21.772, 1.09, (1.834, 37.16)),
    (159.5909, 0.02, None),  # 5
    (10.9492, 1.29, (1.83481, 42.73)),
    (35.8126, 0.22, None),
    (9.5935, 0.2, (1.83481, 42.73)),
    (1.7889, 1.26, None),
    (-6.7526, 0.18, (1.83481, 42.73)),  # 10
    (7.313, 0.03, None),
    (3.5815, 1.03, (1.84666, 23.78)),
    (-4.9605, 0.18, (1.83481, 42.73)),
    (9.6273, 10.32, None),
    (0.0, 1.24, None),  # 15: stop
    (11.6014, 0.64, (1.6516, 58.55)),
    (-9.8113, 0.07, None),
    (-8.0972, 0.2, (1.83481, 42.73)),
    (4.8976, 0.78, (1.74, 28.3)),
    (-31.4393, 0.74, None),  # 20
    (6.9839, 0.62, (1.497, 81.54)),
    (-103.052, 0.02, None),
    (7.0647, 0.22, (1.83481, 42.73)),
    (3.5862, 0.71, (1.497, 81.54)),
    (11.5212, 2.82, None),  # 25
    (5.0488, 0.67, (1.497, 81.54)),
    (-24.2779, 0.2, (1.90366, 31.32)),
    (4.9176, 0.11, None),
    (3.873, 1.0, (1.56867, 58.5)),
    (-5.0315, 0.49, None),  # 30
    (0.0, 5.95, (1.51632, 64)),
    (0.0, 0.0, (1.51632, 64)),
    (0.0, 0.65, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    29: (-1.15195347, 4.1590738e-06, -7.9759801e-04, 1.8385139e-03, -3.73271e-03, 3.7234697e-03, -2.7756367e-03, 2.419033e-03, -1.931627e-03, 1.1289251e-03, -7.1096327e-04, 5.1791254e-04, -2.5816534e-04, 6.7230097e-05, -7.0580591e-06),
    30: (-3.6729173, -8.8896478e-08, -9.4290407e-04, -1.1365123e-03, 4.5699901e-04, 4.4474607e-05, 1.2328148e-05, -6.1872238e-05, 3.7844232e-05, -1.7144329e-05, -6.9488377e-06, 1.5163615e-05, -8.9789804e-06, 2.5042247e-06, -2.8028124e-07),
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
