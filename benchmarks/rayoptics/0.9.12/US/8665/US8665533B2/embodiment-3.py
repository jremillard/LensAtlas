"""US8665533B2/embodiment-3: camera lens, 5 elements, 6.56 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.56 / 3.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-753.587, 0.5, (1.513, 70.7)),  # 1
    (5.39, 1.749, None),
    (9.64, 1.713, (1.821, 24.1)),
    (13.934, 11.943, None),
    (0.0, 0.0, None),  # 5: stop
    (3.903, 1.573, (1.755, 40.4)),
    (-28.822, 0.2, None),
    (10.671, 0.65, (1.821, 24.1)),
    (3.256, 5.433, None),
    (45.168, 1.615, (2.001, 25.5)),  # 10
    (-39.733, 2.952, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.690659, 2.135757e-05, -2.301943e-05, 7.822465e-07, -4.538396e-09),
    4: (-2.126241, -2.786926e-04, -3.334764e-05, 1.427914e-06, -2.839117e-08),
    6: (-0.705166, 1.467241e-03, 7.605664e-05, -1.743266e-06, 0.0),
    7: (-10.826915, 8.508508e-05, -3.353116e-05, 5.105271e-07, 0.0),
    8: (-0.545442, -6.052017e-03, 3.109667e-04, 0.0, 0.0),
    9: (-1.0, -3.853703e-04, 7.154881e-04, 9.064496e-05, 0.0),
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
