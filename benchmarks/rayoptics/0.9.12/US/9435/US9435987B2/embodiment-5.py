"""US9435987B2/embodiment-5: camera lens, 9 elements, 10.65 mm, f/1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 10.65 / 1.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.108, 1.1, (1.805, 40.9)),  # 1
    (11.92, 6.16, None),
    (-21.3, 0.8, (1.593, 68.62)),
    (-55.705, 0.1, None),
    (42.56, 2.12, (2.104, 17.2)),  # 5
    (243.369, 18.07, None),
    (25.486, 2.75, (1.69, 53)),
    (62.982, 0.1, None),
    (19.691, 3.35, (1.911, 35.25)),
    (450.306, 0.47, None),  # 10
    (17.386, 4.3, (1.729, 54.67)),
    (-163.653, 0.82, (1.923, 20.88)),
    (9.593, 6.38, None),
    (0.0, 1.8, None),  # 14: stop
    (22.52, 2.17, (1.771, 47.1)),  # 15
    (303.685, 7.0, None),
    (21.908, 2.48, (1.719, 52.39)),
    (84.428, 5.29, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.5, None),  # 20
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.983463e-05, 6.153344e-08, -1.69374e-10, 2.441991e-13),
    2: (-1.0, 1.190639e-05, 1.269381e-09, 4.512038e-11, -2.187866e-13),
    7: (-0.219732, -3.09605e-05, -5.913782e-08, -1.809691e-09, 0.0),
    8: (24.999521, -2.153684e-05, -1.034511e-07, -1.989367e-09, 0.0),
    15: (0.0, 7.964711e-05, 5.682117e-07, 1.603637e-08, 0.0),
    16: (0.0, 9.895032e-05, 5.754636e-07, 2.168339e-08, 0.0),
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
print(json.dumps(out))
