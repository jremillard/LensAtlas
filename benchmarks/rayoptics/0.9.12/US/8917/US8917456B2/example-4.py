"""US8917456B2/example-4: camera lens, 9 elements, 58.21 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 58.21 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.2298, 3.5, (1.72916, 54.7)),  # 1
    (177.7672, 0.1, None),
    (29.0, 4.0, (1.62041, 60.3)),
    (54.0982, 0.1, None),
    (17.6912, 4.13, (1.8061, 40.9)),  # 5
    (75.6007, 1.01, (1.72825, 28.5)),
    (13.0001, 4.2, None),
    (0.0, 2.6, None),  # 8: stop
    (0.0, 1.0, (1.62588, 35.7)),
    (18.0, 3.01, (1.497, 81.5)),  # 10
    (28.1242, 3.0, None),
    (23.4897, 2.12, (1.68893, 31.1)),
    (110.7714, 1.2, None),
    (-90.6983, 1.0, (1.804, 46.6)),
    (26.3971, 3.0, None),  # 15
    (37.1302, 4.8, (1.713, 53.9)),
    (-42.1003, 21.88, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 2.795101e-05, 3.712799e-07, -2.941544e-09, 1.312374e-10),
    13: (0.0, 4.010963e-05, 4.433925e-07, -5.119166e-09, 1.762382e-10),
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
