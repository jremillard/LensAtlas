"""US9541743B2/example-8: camera lens, 13 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 10 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.8679, 0.872, (1.67003, 47.23)),  # 1
    (12.8384, 0.073, (1.52771, 41.86)),
    (11.2617, 5.209, None),
    (-46.1298, 0.751, (1.497, 81.54)),
    (24.909, 10.522, None),  # 5
    (30.7719, 0.78, (1.74077, 27.79)),
    (12.3571, 6.351, (1.738, 32.26)),
    (-62.9591, 19.225, None),
    (30.4509, 2.257, (1.51742, 52.43)),
    (-69.9484, 1.37, None),  # 10
    (-22.3193, 0.509, (1.72916, 54.68)),
    (4825.4325, 1.453, None),
    (0.0, 9.613, None),  # 13: stop
    (156.9934, 0.587, (1.804, 46.58)),
    (12.6311, 4.398, (1.497, 81.54)),  # 15
    (-10.848, 0.222, None),
    (-9.8962, 1.217, (1.804, 46.58)),
    (104.4568, 5.189, (1.497, 81.54)),
    (-17.422, 0.096, None),
    (138.561, 4.469, (1.497, 81.54)),  # 20
    (-16.4603, 0.228, None),
    (51.654, 2.155, (1.67003, 47.23)),
    (-152.6019, 8.77, None),
    (0.0, 33.914, (1.51633, 64.14)),
    (0.0, 1.453, (1.50847, 61.19)),  # 25
    (0.0, 0.003649, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 6.7776168e-06, -5.7833183e-05, -4.9497647e-06, 2.0585791e-06, -2.197898e-07, -1.3484847e-07, 4.9158816e-08, -7.3692226e-09, 6.1627499e-10, -4.8390077e-11, 5.2879972e-12, -3.943968e-13, 1.1068858e-14, 2.1443745e-17),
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
