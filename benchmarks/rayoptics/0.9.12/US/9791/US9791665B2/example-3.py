"""US9791665B2/example-3: camera lens, 11 elements, 16.424 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 16.424 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.32311, 1.3, (1.59282, 68.62)),  # 1
    (15.40457, 4.177, None),
    (20.80285, 1.3, (1.5067, 70.54)),
    (12.66419, 4.641, None),
    (17.93482, 1.3, (1.59282, 68.62)),  # 5
    (13.12611, 12.011, None),
    (39.01085, 2.549, (1.84139, 24.56)),
    (811.62123, 3.916, None),
    (31.34519, 4.566, (1.497, 81.61)),
    (-27.06072, 0.15, None),  # 10
    (272.07135, 1.3, (1.713, 53.94)),
    (36.8938, 2.343, None),
    (0.0, 3.426, None),  # 13: stop
    (-15.85819, 1.3, (1.68893, 31.16)),
    (28.46829, 4.922, (1.43875, 94.94)),  # 15
    (-22.22051, 0.275, None),
    (30.71096, 4.966, (1.55332, 71.68)),
    (-28.25748, 0.15, None),
    (68.26526, 2.555, (1.67, 51.63)),
    (-82.72755, 1.0, None),  # 20
    (28.5128, 1.3, (1.49831, 65.13)),
    (17.19427, 22.553, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 3.002, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -4.1271169e-05, -1.7556504e-07, 8.8288331e-09, -4.4181124e-10, 8.3803198e-12, -8.3566891e-14, 4.245488e-16, -8.9623284e-19, 7.3889173e-23),
    20: (0.0, 3.3353055e-05, -3.0710009e-07, 8.7384912e-09, -1.167823e-10, 5.0644025e-13, 3.5530293e-15, -1.6294666e-17, -3.0349552e-19, 1.7206516e-21),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
