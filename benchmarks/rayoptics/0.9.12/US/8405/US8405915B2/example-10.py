"""US8405915B2/example-10: camera lens, 21 elements, 81.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (129.9076, 3.6, (1.83481, 42.7)),  # 1
    (75.6303, 8.5, (1.49782, 82.6)),
    (442.7333, 0.1, None),
    (110.924, 7.5, (1.49782, 82.6)),
    (-816.2615, 11.0323, None),  # 5
    (85.9708, 3.2, (1.84666, 23.8)),
    (62.0564, 9.0, (1.58913, 61.2)),
    (598.8161, 2.0, None),
    (884.9284, 2.0, (1.7905, 45)),
    (71.3911, 4.2, None),  # 10
    (-106.639, 2.0, (1.755, 52.3)),
    (36.8443, 6.0, (1.80809, 22.8)),
    (-267.9233, 1.8, None),
    (-62.3635, 1.7, (1.804, 46.6)),
    (94.6941, 48.6029, None),  # 15
    (144.0036, 4.0, (1.744, 44.8)),
    (-91.4279, 0.1, None),
    (64.8767, 8.4, (1.603, 65.5)),
    (-64.8767, 1.8, (1.84666, 23.8)),
    (1898.9739, 0.1, None),  # 20
    (68.6533, 2.3, (1.48749, 70.5)),
    (136.9385, 13.9941, None),
    (129.025, 1.3, (1.62004, 36.3)),
    (57.4273, 1.8, None),
    (-92.5865, 3.1, (1.79504, 28.7)),  # 25
    (-27.0013, 1.3, (1.744, 44.8)),
    (332.0147, 4.1, None),
    (0.0, 26.2541, None),  # 28: stop
    (27.5541, 4.2, (1.48749, 70.5)),
    (167.5525, 7.1, None),  # 30
    (55.7759, 1.3, (1.7552, 27.5)),
    (18.2265, 8.6, (1.51823, 58.9)),
    (-60.8589, 6.1601, None),
    (-27.7779, 1.3, (1.804, 46.6)),
    (27.7779, 5.6, (1.78472, 25.7)),  # 35
    (-84.52, 45.657028, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.1546e-06, 2.2711e-10, 6.5905e-13, -2.0618e-16),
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
