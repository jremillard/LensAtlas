"""US10663705B2/example-13: camera lens, 13 elements, 14.43 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 14.43 / 1.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.393, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (29.854, 1.5, (1.497, 81.61)),
    (15.05, 5.3, None),
    (26.142, 5.48, (2.001, 29.14)),  # 5
    (-57.508, 1.0, (1.72916, 54.68)),
    (18.187, 8.78, None),
    (-17.166, 1.2, (1.85478, 24.8)),
    (40.532, 5.69, (1.72916, 54.68)),
    (-24.507, 0.4, None),  # 10
    (87.779, 4.9, (2.001, 29.14)),
    (-32.145, 0.4, None),
    (37.708, 5.99, (1.72916, 54.68)),
    (-23.914, 1.2, (2.001, 29.14)),
    (-337.234, 1.0, None),  # 15
    (0.0, 4.1, None),  # 16: stop
    (57.399, 1.2, (1.9027, 31)),
    (19.133, 8.39, None),
    (244.887, 3.72, (1.603, 65.44)),
    (-33.663, 0.2, None),  # 20
    (72.29, 3.02, (1.497, 81.61)),
    (-49.74, 2.1, None),
    (55.596, 2.09, (1.618, 63.4)),
    (202.632, 11.0, None),
    (0.0, 4.0, (1.51633, 64.14)),  # 25
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.54005e-05, -1.04347e-07, 1.95885e-10),
    4: (0.0, 6.23139e-06, -7.93262e-08, -4.84356e-10),
    17: (0.0, -6.71946e-05, 4.85285e-07, -1.88865e-09),
    18: (0.0, -6.450306e-05, 4.03838e-07, -1.69636e-09),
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
