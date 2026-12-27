"""US9116325B2/example-1: miniature camera lens, 5 elements, 3.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.24 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11, None),  # 1: stop
    (1.601, 0.46, (1.5447, 56.2)),
    (-52.308, 0.09, None),
    (2.555, 0.23, (1.6347, 23.9)),
    (1.174, 0.28, None),  # 5
    (3.562, 0.43, (1.5447, 56.2)),
    (-79.76, 0.4, None),
    (-2.023, 0.56, (1.5447, 56.2)),
    (-0.828, 0.29, None),
    (-33.108, 0.41, (1.5447, 56.2)),  # 10
    (1.094, 0.55, None),
    (0.0, 0.11, (1.5163, 64.1)),
    (0.0, 0.302831, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.4298, 8.8209e-03, -2.2884e-02, 9.9955e-02, -2.035e-02, 0.0),
    3: (-30.0, 5.3259e-02, 3.9459e-02, 1.181e-01, 0.0, 0.0),
    4: (-24.111, -7.7925e-02, 1.7032e-01, -8.1416e-02, 0.0, 0.0),
    5: (-3.1704, -1.2692e-01, 3.7367e-01, -3.7843e-01, 1.5856e-01, 0.0),
    6: (3.609, -3.7223e-02, -3.7403e-02, 9.1073e-02, -2.9671e-02, 0.0),
    7: (25.296, 1.43e-02, 9.6969e-03, -1.002e-01, 8.1413e-02, 0.0),
    8: (-20.943, -2.471e-01, 5.2088e-01, -4.7233e-01, 2.0566e-01, -3.5669e-02),
    9: (-3.6289, -1.9124e-01, 2.3722e-01, -6.2971e-02, 0.0, 0.0),
    10: (26.758, -5.175e-02, -3.6361e-03, 8.585e-03, -1.3589e-03, 0.0),
    11: (-7.9207, -6.5028e-02, 1.3152e-02, -2.918e-03, 2.4724e-04, 0.0),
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
