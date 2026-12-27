"""US9116325B2/example-2: miniature camera lens, 5 elements, 3.24 mm. RayOptics 0.9.12.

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
    (1.595, 0.46, (1.5447, 56.2)),
    (-51.611, 0.09, None),
    (2.596, 0.23, (1.6347, 23.9)),
    (1.185, 0.28, None),  # 5
    (3.488, 0.43, (1.5447, 56.2)),
    (-100.0, 0.42, None),
    (-2.076, 0.54, (1.5447, 56.2)),
    (-0.83, 0.21, None),
    (-100.0, 0.49, (1.5447, 56.2)),  # 10
    (1.055, 0.56, None),
    (0.0, 0.11, (1.5163, 64.1)),
    (0.0, 0.292613, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.4095, 7.3193e-03, -2.0965e-02, 9.1052e-02, -1.267e-02, 0.0),
    3: (30.0, 5.3274e-02, 3.4692e-02, 1.1872e-01, 0.0, 0.0),
    4: (-23.724, -7.5902e-02, 1.6927e-01, -7.9608e-02, 0.0, 0.0),
    5: (-2.9883, -1.3077e-01, 3.7353e-01, -3.7387e-01, 1.5652e-01, 0.0),
    6: (3.3098, -3.5098e-02, -3.197e-02, 7.5298e-02, -1.8796e-02, 0.0),
    7: (30.0, 1.3173e-02, -2.0301e-02, -4.2832e-02, 1.9297e-02, 2.7915e-02),
    8: (-21.186, -2.139e-01, 4.0736e-01, -3.364e-01, 1.1599e-01, -1.1876e-02),
    9: (-3.8096, -1.8968e-01, 2.3028e-01, -6.1004e-02, 0.0, 0.0),
    10: (-30.0, -7.5032e-02, 9.7472e-03, 6.3551e-03, -1.3521e-03, 0.0),
    11: (-7.8932, -6.7887e-02, 1.475e-02, -3.1805e-03, 2.4926e-04, 0.0),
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
