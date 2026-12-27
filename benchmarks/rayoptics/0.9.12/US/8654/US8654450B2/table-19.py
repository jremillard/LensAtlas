"""US8654450B2/table-19: camera lens, 9 elements, 3.8 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 3.8 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.9203, 0.65, (1.8467, 23.7848)),  # 1
    (9.166, 2.8267, None),
    (0.0, 5.5, (1.9229, 20.8804)),
    (0.0, 0.0, None),
    (0.0, 5.5, (1.9229, 20.8804)),  # 5
    (0.0, 0.1, None),
    (19.9057, 2.6445, (1.6226, 58.164)),
    (-15.8959, 0.65, None),
    (-19.5232, 0.65, (1.883, 40.8054)),
    (11.0072, 0.8189, None),  # 10
    (-101.3319, 0.65, (1.618, 63.3959)),
    (6.8637, 1.5465, (1.9229, 20.8804)),
    (18.8729, 12.9284, None),
    (0.0, 0.35, None),  # 14: stop
    (8.7188, 2.662, (1.6584, 50.8546)),  # 15
    (-8.2818, 0.8, (1.9108, 35.25)),
    (-5629.9446, 5.0638, None),
    (4.2746, 3.0969, (1.6063, 63.711)),
    (-49.8266, 0.796, None),
    (-12.1926, 0.8627, (1.817, 24.2)),  # 20
    (13.4082, 3.1464, None),
    (0.0, 2.12, (1.5168, 64.1983)),
    (0.0, 1.6372, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.229, -1.8796e-05, -1.7095e-07, 1.6655e-09, -1.448e-12),
    21: (10.0, 4.2222e-03, 3.1092e-04, -1.9492e-05, 9.8502e-06),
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
