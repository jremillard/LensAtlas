"""US12529873B2/example-1: camera lens, 21 elements, 71.501 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.501 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (116.34563, 2.8, (2.001, 29.12)),  # 1
    (85.133, 9.7, (1.49782, 82.57)),
    (0.0, 0.1, None),
    (92.01324, 7.7, (1.43385, 95.25)),
    (696.98757, 1.59716, None),  # 5
    (58.77, 1.9, (1.603, 65.44)),
    (31.87745, 10.3, None),
    (-186.53352, 1.6, (1.49782, 82.57)),
    (105.34866, 0.8, None),
    (41.08366, 3.7, (1.66382, 27.35)),  # 10
    (64.00891, 5.5, None),
    (-71.62319, 1.9, (1.49782, 82.57)),
    (88.67881, 37.80333, None),
    (69.46271, 3.2, (1.94595, 17.98)),
    (201.8299, 14.09965, None),  # 15
    (126.26563, 4.7, (1.49782, 82.57)),
    (-126.26563, 0.1, None),
    (47.66354, 3.85, (1.49782, 82.57)),
    (122.86616, 4.24982, None),
    (0.0, 3.5, None),  # 20: stop
    (-84.82141, 1.8, (1.92286, 20.88)),
    (52.171, 5.0, (1.49782, 82.57)),
    (-170.93248, 5.35666, None),
    (111.64091, 1.7, (1.85026, 32.35)),
    (60.55636, 2.0, None),  # 25
    (58.68256, 7.7, (1.59306, 66.97)),
    (-55.839, 1.7, (1.62004, 36.4)),
    (-95.85894, 1.3, None),
    (58.0393, 2.7, (1.801, 34.92)),
    (135.30037, 3.81632, None),  # 30
    (-369.28597, 2.0, (1.94595, 17.98)),
    (-98.65201, 0.8, None),
    (1344.92022, 1.25, (1.713, 53.96)),
    (37.13115, 28.12371, None),
    (119.39985, 3.85, (1.90265, 35.77)),  # 35
    (-119.39985, 3.7896, None),
    (-83.23047, 1.9, (1.51696, 64.14)),
    (-335.27926, 4.1, None),
    (-54.71091, 1.9, (1.56384, 60.71)),
    (-276.64763, 32.546997, None),  # 40
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (0.0, -2e-06, 8.31e-10, -6.83e-12, 2.63e-14, -3.55e-17),
    37: (0.0, 1.18e-06, 1.63e-09, -7.32e-12, 2.41e-14, -2.65e-17),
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
