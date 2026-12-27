"""US8405915B2/example-13: camera lens, 21 elements, 81.6 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 81.6 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (131.5273, 3.6, (1.83481, 42.7)),  # 1
    (75.289, 8.6, (1.49782, 82.6)),
    (468.3641, 0.1, None),
    (106.0385, 7.7, (1.49782, 82.6)),
    (-928.7919, 11.5037, None),  # 5
    (87.6, 3.2, (1.84666, 23.8)),
    (63.011, 8.8, (1.58913, 61.2)),
    (553.3485, 2.0055, None),
    (949.914, 2.0, (1.7905, 45)),
    (72.9166, 4.2, None),  # 10
    (-105.9661, 2.0, (1.755, 52.3)),
    (36.639, 6.1, (1.80809, 22.8)),
    (-262.3986, 1.8, None),
    (-62.0851, 1.7, (1.804, 46.6)),
    (89.8014, 47.4566, None),  # 15
    (156.9157, 4.1, (1.744, 44.8)),
    (-87.6277, 0.1, None),
    (64.6661, 6.2, (1.603, 65.5)),
    (-64.645, 1.8, (1.84666, 23.8)),
    (-1644.6864, 0.1, None),  # 20
    (62.7701, 2.4, (1.48749, 70.5)),
    (114.6467, 14.0706, None),
    (114.8569, 1.3, (1.62004, 36.2)),
    (54.8911, 1.8, None),
    (-92.2541, 3.1, (1.79504, 28.7)),  # 25
    (-27.018, 1.3, (1.744, 44.8)),
    (193.5011, 4.1, None),
    (0.0, 27.0683, None),  # 28: stop
    (27.2612, 4.4, (1.48749, 70.5)),
    (298.2465, 6.2, None),  # 30
    (61.8805, 1.3, (1.7552, 27.5)),
    (17.991, 7.7, (1.51823, 58.9)),
    (-53.6762, 5.8957, None),
    (-27.3003, 1.3, (1.804, 46.6)),
    (27.306, 5.7, (1.78472, 25.7)),  # 35
    (-81.4626, 49.175574, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.2623e-06, 2.9682e-10, 5.787e-13, -1.2302e-16),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
