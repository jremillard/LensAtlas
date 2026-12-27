"""US8477434B2/example-3: miniature camera lens, 4 elements, 4.62 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.62 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.0, 0.8, (1.5247, 56.2)),
    (-2.97, 0.05, None),
    (85.0, 0.32, (1.6142, 26)),
    (1.8, 1.2, None),  # 5
    (-2.65, 0.41, (1.585, 29)),
    (-2.58, 0.05, None),
    (0.97, 0.45, (1.5247, 56.2)),
    (0.89, 0.65, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 1.0485, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.569862, -3.582961e-02, -5.514193e-02, 2.111546e-02, -2.100983e-02, 0.0, 0.0, 0.0),
    3: (-34.48672, -6.360458e-02, -9.427583e-03, 9.524746e-02, -6.873108e-02, 0.0, 0.0, 0.0),
    4: (2982.38, -1.418555e-02, 2.586552e-03, 1.13057e-01, -2.629102e-02, -5.544998e-02, 1.816254e-02, 0.0),
    5: (-7.256649, 5.014734e-02, 2.040062e-02, 2.801411e-02, -7.373615e-02, 1.620376e-01, -1.064979e-01, 0.0),
    6: (-56.49491, 5.512272e-02, -5.927976e-02, -3.831064e-03, -1.9207e-03, 2.760719e-05, 2.590711e-03, -1.48451e-03),
    7: (0.8337932, 9.156358e-02, -3.623063e-02, -1.090108e-02, 2.123807e-03, 9.363177e-04, 4.993016e-05, -9.772932e-05),
    8: (-3.922049, -8.85696e-02, 2.891737e-03, 3.554763e-03, -1.09778e-04, -4.482765e-05, -1.323961e-05, 2.318158e-06),
    9: (-3.004436, -1.04505e-01, 2.512839e-02, -3.446471e-03, 1.329201e-05, 4.482654e-05, -1.526123e-06, -1.704036e-07),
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
