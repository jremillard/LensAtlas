"""US11841486B2/example-6: camera lens, 13 elements, 48.498 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 48.498 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-247.95976, 2.8, (1.77791, 26.1)),  # 1
    (75.89689, 11.01, None),
    (114.39503, 7.0, (1.92286, 18.9)),
    (-837.42367, 0.1, None),
    (69.26549, 11.0, (1.58525, 61.72)),  # 5
    (196.03197, 0.1, None),
    (84.81564, 7.038, (1.53775, 74.7)),
    (1034.21503, 0.1, None),
    (91.91092, 5.0, (1.53775, 74.7)),
    (177.41757, 0.1, None),  # 10
    (33.30279, 12.0, (1.883, 39.22)),
    (-424.49645, 1.51, (1.72186, 28.91)),
    (61.07419, 1.5, None),
    (98.63832, 1.5, (1.91717, 19.14)),
    (21.0813, 7.0, None),  # 15
    (0.0, 10.1, None),  # 16: stop
    (-22.42941, 1.1, (1.5878, 39.22)),
    (23.14403, 7.4, (1.883, 39.22)),
    (-31.61388, 1.0, None),
    (-33.94641, 1.8, (1.61724, 36.28)),  # 20
    (173.48601, 0.1, None),
    (47.71113, 7.271, (1.81834, 46.17)),
    (-26.72012, 1.21, (1.69584, 30.3)),
    (-56.34422, 14.4, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    20: (0.0, -2.3773046e-05, 5.6674484e-06, 5.6970844e-08, -1.9176909e-07, 1.9626233e-08, 2.9049337e-09, -6.6057808e-10, -1.9889473e-11, 1.0577029e-11, 7.5098137e-15, -9.7929627e-14, 7.5328476e-16, 5.339813e-16, -4.299277e-18, -1.5949215e-18, 7.7287369e-21, 2.0144963e-21),
    21: (0.0, 3.0929722e-06, 4.8487684e-06, -5.045691e-07, 1.525801e-08, 6.7914018e-09, -1.552488e-09, -1.1339723e-11, 2.411589e-11, -4.6114184e-13, -1.866018e-13, 3.8327989e-15, 7.9224149e-16, -7.760186e-18, -1.7504256e-18, -2.1972718e-20, 1.5807498e-21, 7.7734912e-23),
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
