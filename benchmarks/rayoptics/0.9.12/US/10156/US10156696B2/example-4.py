"""US10156696B2/example-4: wide-angle lens, 10 elements, 5.151 mm, f/2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 5.151 / 2.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.59061, 2.0, (1.85, 43)),  # 1
    (10.72261, 3.32, None),
    (-583.05777, 3.453, (1.61881, 63.85)),
    (10.18849, 2.405, None),
    (29.12987, 3.576, (1.65615, 33.13)),  # 5
    (-40.23407, 0.2, None),
    (72.739, 1.0, (1.85, 43)),
    (9.21576, 2.951, None),
    (20.52504, 8.184, (1.57859, 40.26)),
    (-14.69801, 6.732, None),  # 10
    (0.0, 2.693, None),  # 11: stop
    (32.28954, 5.831, (1.53527, 48.39)),
    (-16.33151, 0.2, None),
    (271.71087, 0.984, (1.84999, 37.42)),
    (13.55938, 0.2, None),  # 15
    (11.88979, 6.87, (1.497, 81.61)),
    (-8.84886, 1.0, (1.84999, 24.6)),
    (-23.61028, 0.2, None),
    (18.33481, 3.522, (1.6779, 54.89)),
    (-52.65836, 5.0, None),  # 20
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 5.343, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, -6.9388939e-19, 7.687154e-04, 1.6840893e-04, -1.1664538e-04, 2.3237678e-05, -2.1482811e-08, -8.390347e-07, 1.141283e-07, 7.8173996e-09, -2.9410237e-09, 9.9891637e-11, 3.1089599e-11, -2.787551e-12, -1.1367994e-13, 2.2401598e-14, -3.175609e-16, -6.3204598e-17, 2.4717007e-18),
    4: (0.0, 4.0657581e-18, 1.1909668e-03, -1.2778413e-04, 4.9057285e-05, -5.6774599e-05, 2.2141979e-05, -4.6062874e-07, -1.6847078e-06, 2.8335744e-07, 4.2026405e-08, -1.3449225e-08, -1.3771446e-10, 2.8291896e-10, -1.156715e-11, -2.8747802e-12, 1.965422e-13, 1.1493007e-14, -9.8888803e-16),
    19: (0.0, -3.7947076e-19, -8.9895394e-05, 4.5252741e-05, -1.1773268e-05, -6.7437778e-07, 6.5234617e-07, 2.0046525e-08, -2.4690616e-08, -1.004883e-09, 6.9573624e-10, 1.8008575e-11, -1.2346607e-11, -1.1371194e-13, 1.2830328e-13, -7.1039614e-17, -7.2248905e-16, 2.2373975e-18, 1.7146947e-18),
    20: (0.0, 2.6020852e-19, -9.3382608e-05, 9.3995131e-05, -1.1766785e-05, -5.7989389e-06, 1.3098721e-06, 2.2111807e-07, -6.0876563e-08, -5.1250399e-09, 1.5522888e-09, 7.5201837e-11, -2.3718204e-11, -6.9014152e-13, 2.1592181e-13, 3.6374408e-15, -1.0761763e-15, -8.4047408e-18, 2.2511307e-18),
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
