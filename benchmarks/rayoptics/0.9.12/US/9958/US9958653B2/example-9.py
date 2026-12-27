"""US9958653B2/example-9: camera lens, 12 elements, 24.74 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 24.74 / 1.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (116.266, 1.5, (1.51633, 64.14)),  # 1
    (25.717, 3.68, None),
    (60.055, 3.25, (2.001, 29.13)),
    (549.816, 0.4, None),
    (25.75, 4.3, (2.001, 29.13)),  # 5
    (73.371, 2.59, (1.69895, 30.13)),
    (15.387, 10.67, None),
    (-16.516, 1.2, (1.72825, 28.46)),
    (31.039, 8.0, (1.497, 81.61)),
    (-22.028, 1.4, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (110.34, 5.84, (2.001, 29.13)),
    (-36.817, 0.4, None),
    (32.663, 7.08, (1.72916, 54.68)),
    (-38.391, 1.2, (2.00069, 25.46)),  # 15
    (148.534, 2.1, None),
    (59.611, 1.2, (1.7432, 49.34)),
    (20.525, 7.68, None),
    (73.228, 5.69, (1.497, 81.61)),
    (-19.916, 0.4, None),  # 20
    (23.197, 2.0, (2.001, 29.13)),
    (20.305, 14.24, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.54908e-06, -1.26063e-08, 2.84478e-11, -9.00492e-14),
    17: (0.0, 2.0777e-06, -1.50101e-07, 3.10129e-10, 0.0),
    18: (0.0, 1.40527e-05, -1.50608e-07, -2.9706e-11, 4.02049e-13),
    19: (0.0, 1.4489e-06, 4.50889e-08, -1.12829e-10, 0.0),
    20: (0.0, 2.07584e-05, -6.95062e-09, 1.34767e-10, 0.0),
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
