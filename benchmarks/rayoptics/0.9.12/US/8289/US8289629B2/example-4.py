"""US8289629B2/example-4: miniature camera lens, 4 elements, 3.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 3.7 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.7289, 0.88, (1.5283, 56.45)),  # 1
    (-3.3387, 0.1, (1.6402, 23.38)),
    (10.9103, 0.1, None),
    (0.0, 0.14, None),  # 4: stop
    (-4.5087, 1.38, (1.5886, 30.21)),  # 5
    (-1.1318, 0.67, None),
    (-1.1891, 0.38, (1.6412, 23.9)),
    (10.2398, 0.3, None),
    (0.0, 0.55, (1.5183, 64.14)),
    (0.0, 0.3, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1608, 2.7771e-02, 1.1015e-02, 2.6909e-03, 0.0),
    2: (-18.3926, -7.7303e-02, 0.0, -9.1173e-03, 0.0),
    3: (54.3775, -8.2947e-03, -5.1992e-02, -1.207e-02, 0.0),
    5: (14.6735, -9.4106e-02, -4.5784e-02, -1.5287e-01, 0.0),
    6: (-2.2985, -8.9822e-02, 1.0786e-04, -7.1706e-03, 0.0),
    7: (-3.3189, -9.1252e-02, -1.2137e-03, 2.7849e-04, 0.0),
    8: (19.5857, -3.8961e-02, 6.1177e-03, -6.3729e-04, 4.8526e-07),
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
