"""US8405915B2/example-8: camera lens, 21 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (141.4367, 3.6, (1.83481, 42.7)),  # 1
    (77.5835, 9.1, (1.49782, 82.6)),
    (1217.2505, 0.1, None),
    (98.6776, 7.2, (1.49782, 82.6)),
    (1816.6879, 11.6403, None),  # 5
    (86.845, 3.2, (1.84666, 23.8)),
    (61.4144, 8.6, (1.58913, 61.2)),
    (586.4327, 2.0, None),
    (1000.0, 2.0, (1.7905, 45)),
    (78.7985, 3.8, None),  # 10
    (-115.6092, 2.0, (1.755, 52.3)),
    (34.4861, 6.2, (1.80809, 22.8)),
    (-217.362, 1.5, None),
    (-71.6505, 1.7, (1.816, 46.6)),
    (63.5472, 49.5877, None),  # 15
    (135.7647, 4.1, (1.744, 44.8)),
    (-89.5215, 0.2, None),
    (60.1055, 6.6, (1.618, 63.4)),
    (-61.6315, 1.8, (1.84666, 23.8)),
    (587.4989, 0.1, None),  # 20
    (54.0842, 2.9, (1.48749, 70.5)),
    (108.0347, 11.5139, None),
    (78.4319, 1.3, (1.84666, 23.8)),
    (51.4225, 2.8, None),
    (-89.2197, 3.2, (1.80518, 25.4)),  # 25
    (-26.3728, 1.3, (1.744, 44.8)),
    (162.3606, 4.1, None),
    (0.0, 27.3128, None),  # 28: stop
    (57.0723, 4.1, (1.48749, 70.5)),
    (-47.3394, 0.8, None),  # 30
    (135.0079, 7.6, (1.51742, 52.3)),
    (-31.0619, 1.7, (1.80518, 25.4)),
    (-114.3448, 6.7527, None),
    (-46.0933, 1.3, (1.816, 46.6)),
    (31.0312, 4.4, (1.7552, 27.5)),  # 35
    (-181.0133, 53.875712, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.7255e-06, 2.4724e-10, 7.1737e-13, -1.7822e-16),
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
