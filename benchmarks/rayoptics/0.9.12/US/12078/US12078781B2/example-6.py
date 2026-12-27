"""US12078781B2/example-6: camera lens, 10 elements, 31.22 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 31.22 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-64.5719, 1.92, (1.88202, 37.22)),  # 1
    (15.0, 3.29, None),
    (17.1827, 2.89, (1.85451, 25.15)),
    (-68.0034, 3.36, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.4675, 1.44, (1.9515, 29.83)),
    (-16.2635, 1.34, None),
    (-35.6978, 1.0, (1.92286, 20.88)),
    (23.8289, 5.51, (1.497, 81.54)),
    (-12.0465, 0.1, None),  # 10
    (273.9307, 4.69, (1.788, 47.37)),
    (-15.0001, 1.5, None),
    (74.3499, 3.04, (2.1042, 17.02)),
    (-42.6291, 0.71, (1.95375, 32.32)),
    (15.0, 13.0, None),  # 15
    (258.8635, 4.69, (1.48749, 70.24)),
    (-18.1519, 1.1, (1.816, 46.62)),
    (-62.7756, 18.39, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, -0.01269, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.6653916e-04, -1.2304628e-05, 2.2964645e-07, -2.2792735e-09, -8.8886102e-12, 4.0832323e-13, -2.2479098e-15),
    2: (0.0, 4.7809649e-04, -1.1383025e-05, 1.0984164e-07, 1.591598e-09, -3.6617423e-11, -1.0568088e-12, 2.413677e-14),
    6: (0.0, 2.7668107e-04, -3.152645e-07, -2.3411177e-08, -2.9892902e-09, 3.7842314e-11, 1.8954014e-13, -1.1887109e-15),
    7: (0.0, 4.4873551e-04, 1.5184738e-06, -2.5516607e-08, -1.6845313e-09, 1.3725476e-11, 2.8227264e-13, -1.1082004e-15),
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
