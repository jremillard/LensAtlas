"""US11199686B2/embodiment-3: wide-angle lens, 7 elements, 1.344 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.344 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.246, 1.377, (1.755, 52.3)),  # 1
    (5.17, 3.484, None),
    (30.811, 0.517, (1.755, 52.3)),
    (3.27, 2.236, None),
    (0.0, 6.457, (1.922, 20.8)),  # 5
    (0.0, 0.833, None),
    (-8.807, 1.193, (1.697, 55.5)),
    (-4.975, 0.087, None),
    (4.408, 1.325, (1.743, 49.3)),
    (41.63, 0.398, None),  # 10
    (0.0, 1.563, None),  # 11: stop
    (-6.997, 0.554, (1.805, 25.5)),
    (2.733, 1.923, (1.755, 52.3)),
    (-6.488, 0.096, None),
    (5.286, 1.388, (1.619, 63.9)),  # 15
    (-80.176, 0.775, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.525, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.728, 1.04e-03, 9.09e-06, 8.23e-06, 9.81e-07),
    10: (35.5, 9.4e-04, -1.54e-04, 5.54e-05, -3.67e-06),
    15: (0.0425, -3.12e-03, -2.29e-04, -4.81e-05, -3.43e-06),
    16: (13.2, -8.73e-04, -1.62e-04, -8.35e-05, 4.76e-06),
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
