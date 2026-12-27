"""US8405915B2/example-3: camera lens, 21 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (103.6585, 3.3, (1.79952, 42.2)),  # 1
    (70.3321, 11.5, (1.49782, 82.5)),
    (-857.8764, 0.1, None),
    (190.7087, 3.3, (1.49782, 82.5)),
    (476.9419, 12.354, None),  # 5
    (88.7228, 3.0, (1.84666, 23.8)),
    (62.1174, 9.3, (1.58913, 61.2)),
    (941.1159, 2.0, None),
    (812.8687, 2.0, (1.816, 46.6)),
    (54.5496, 4.4, None),  # 10
    (-150.4014, 2.0, (1.755, 52.3)),
    (38.1674, 6.8, (1.8081, 22.8)),
    (-214.5779, 1.9, None),
    (-70.5145, 2.0, (1.816, 46.6)),
    (124.9509, 52.6682, None),  # 15
    (50.7734, 5.2, (1.72916, 54.7)),
    (564.7327, 0.2, None),
    (48.4637, 7.8, (1.603, 65.4)),
    (1669.2624, 2.0, (1.84666, 23.8)),
    (51.7876, 0.4, None),  # 20
    (55.164, 5.4, (1.59201, 67)),
    (-176.9769, 6.877, None),
    (59.9693, 2.0, (1.834, 37.2)),
    (34.0018, 2.6, None),
    (-89.7301, 1.8, (1.7725, 49.6)),  # 25
    (43.2387, 2.6, (1.84666, 23.8)),
    (373.8436, 3.3, None),
    (0.0, 19.8202, None),  # 28: stop
    (22.1543, 3.1, (1.58913, 61.2)),
    (43.7426, 4.0, None),  # 30
    (34.8785, 1.2, (1.84666, 23.8)),
    (21.9591, 0.9, None),
    (27.2307, 4.8, (1.48749, 70.5)),
    (-64.5303, 7.8087, None),
    (-31.6046, 1.5, (1.816, 46.6)),  # 35
    (32.9416, 4.5, (1.7552, 27.5)),
    (-98.0294, 54.938581, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-0.8954, -2.443e-06, -1.3165e-09, 1.4951e-12, -2.4416e-15),
    33: (-1.3893, 2.4812e-06, -1.7862e-08, 1.2944e-10, -7.6888e-13),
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
