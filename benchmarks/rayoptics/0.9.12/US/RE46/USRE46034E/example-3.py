"""USRE46034E/example-3: miniature camera lens, 5 elements, 3.907 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.907 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.575, 0.55, (1.5247, 56.2)),
    (-7.276, 0.15, None),
    (-3.502, 0.3, (1.6142, 26)),
    (-19.883, 0.28, None),  # 5
    (-1.831, 0.28, (1.585, 29)),
    (-5.761, 0.36, None),
    (3.4, 0.85, (1.5247, 56.2)),
    (-1.611, 0.3, None),
    (-2.619, 0.33, (1.5247, 56.2)),  # 10
    (3.153, 0.3, None),
    (0.0, 0.15, (1.51633, 64.12)),
    (0.0, 0.9013, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1709914, 1.904787e-02, -1.792465e-02, 0.0, 0.0),
    3: (7.046181, 2.542724e-03, -2.853682e-02, 0.0, 0.0),
    5: (134.1757, -2.342623e-02, 1.151604e-02, 0.0, 0.0),
    6: (-2.664785, -1.221495e-02, -4.16182e-02, -3.48028e-03, 4.7125e-02),
    7: (-10.07092, 3.857254e-03, 1.729519e-02, 1.721151e-02, 1.079714e-02),
    8: (-24.40426, -2.565446e-02, -8.232621e-03, -1.561612e-03, 6.144595e-03),
    9: (0.06497601, 1.149186e-01, -3.897702e-02, 1.270717e-02, 1.21004e-04),
    10: (1.994817, 3.657337e-02, -3.934563e-02, 1.507533e-02, -3.504426e-03),
    11: (0.03526177, -9.6524e-02, 7.275239e-03, -1.425736e-03, -3.842309e-04),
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
