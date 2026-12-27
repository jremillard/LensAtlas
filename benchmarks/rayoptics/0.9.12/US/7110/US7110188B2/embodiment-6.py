"""US7110188B2/embodiment-6: camera lens, 5 elements, 6.3 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.3 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.765, 1.0, (1.525, 56.5)),  # 1
    (-3.014, 0.15, None),
    (0.0, 0.25, None),  # 3: stop
    (3.756, 2.2, (1.7859, 44.2)),
    (-3.0, 0.5, (1.74077, 27.8)),  # 5
    (5.487, 1.72, None),
    (-1.635, 0.85, (1.525, 56)),
    (-1.687, 0.2, None),
    (36.282, 1.88, (1.525, 56)),
    (-34.743, 0.35, None),  # 10
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.2, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.592084, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.195571, 7.74149e-03, 9.31856e-06, 1.82163e-04, 0.0, 0.0),
    2: (-0.476695, 3.03025e-03, -2.75262e-04, 6.79822e-05, 0.0, 0.0),
    7: (-3.14713, -9.56571e-02, 1.68808e-02, 1.00757e-04, 6.89535e-05, -5.12878e-05),
    8: (-0.76043, -1.5868e-03, -2.10354e-03, 1.90493e-03, -3.25846e-05, -1.5745e-05),
    9: (0.807509, 2.59424e-03, -4.99096e-04, 3.87317e-05, -7.18905e-07, -1.09581e-08),
    10: (-0.01, -3.87683e-03, -3.3551e-04, 7.30023e-05, -5.64493e-06, 1.68662e-07),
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
