"""US9491348B2/example-3: camera lens, 8 elements, 55.01 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 55.01 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-44.195, 2.79, (1.64769, 33.8)),  # 1
    (45.156, 7.36, (1.8042, 46.5)),
    (-55.531, 0.4, None),
    (32.741, 1.6, (1.846663, 23.8)),
    (23.041, 5.78, (1.772501, 49.5)),  # 5
    (141.877, 3.5, None),
    (0.0, 3.4, None),  # 7: stop
    (288.225, 1.0, (1.58913, 61.3)),
    (20.502, 3.48, None),
    (32.121, 2.56, (1.945945, 18)),  # 10
    (38.58, 10.23, None),
    (50.57, 10.0, (1.618806, 63.9)),
    (-40.06, 12.08, None),
    (-20.507, 1.2, (1.92286, 20.9)),
    (-39.587, 11.61, None),  # 15
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.33072e-06, -4.88693e-09, 2.62169e-11, -4.08685e-14),
    8: (0.0, -8.376e-06, 2.75129e-08, -4.52202e-11, -3.14848e-14),
    9: (0.0, -1.17002e-05, 2.97673e-08, -1.19407e-10, 1.62932e-13),
    12: (0.0, 2.99609e-06, -1.94234e-08, 1.08119e-10, -6.31321e-13),
    13: (0.0, -1.36175e-06, -4.43648e-08, 2.16698e-10, -7.93153e-13),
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
