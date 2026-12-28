"""US12196926B2/example-1: wide-angle lens, 7 elements, 11.4 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 11.4 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.97, 4.8, (1.536, 56)),  # 1
    (206.08, 1.18, None),
    (8.59, 3.55, (1.583, 59.4)),
    (3.07, 6.44, None),
    (19.99, 5.76, (1.589, 61.2)),  # 5
    (-16.24, 1.3, None),
    (0.0, 2.5, None),
    (0.0, 2.5, None),  # 8: stop
    (0.0, 0.21, None),
    (12.14, 3.0, (1.694, 53.2)),  # 10
    (-41.94, 0.2, None),
    (17.94, 2.29, (1.595, 67.7)),
    (-9.27, 0.81, (2.001, 29.1)),
    (23.1, 0.82, None),
    (16.53, 6.0, (1.536, 56)),  # 15
    (-26.36, 1.6, None),
    (0.0, 1.08, (1.517, 64.2)),
    (0.0, 0.96, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.96, 1.801e-04, -1.515e-06, -3.938e-08, 4.738e-10, -1.428e-12),
    2: (0.0, 1.289e-03, -2.155e-05, 9.639e-08, -6.271e-10, 1.269e-11),
    3: (0.0, -3.05e-04, -2.41e-05, 6.44e-08, 5.467e-09, -5.508e-11),
    4: (-0.8501, -3.599e-03, 1.011e-05, 1.139e-06, -3.006e-08, 2.187e-10),
    15: (1.0, -4.403e-04, 1.099e-05, -1.188e-06, 4.888e-08, -7.735e-10),
    16: (0.0, -4.024e-03, 2.001e-04, -6.527e-06, 1.232e-07, -1.024e-09),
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
