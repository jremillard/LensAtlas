"""US7505214B2/example-4: camera lens, 12 elements, 7.1 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 7.1 / 1.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.853, 1.4, (1.84666, 23.9)),  # 1
    (20.369, 1.25, (1.63555, 22.7)),
    (27.638, 4.85, (1.48749, 70.2)),
    (-131.563, 0.2, None),
    (20.796, 3.9, (1.603112, 60.6)),  # 5
    (128.102, 0.79, None),
    (86.379, 0.7, (1.882997, 40.8)),
    (7.061, 2.71, None),
    (-17.32, 0.67, (1.48749, 70.2)),
    (15.281, 0.84, None),  # 10
    (13.459, 1.51, (1.92286, 18.9)),
    (38.725, 19.77, None),
    (11.503, 3.1, (1.6935, 53.2)),
    (-78.793, 1.5, None),
    (0.0, 2.5, None),  # 15: stop
    (42.214, 0.6, (1.84666, 23.9)),
    (9.101, 0.55, None),
    (20.281, 2.2, (1.583126, 59.4)),
    (-53.458, 8.31, None),
    (15.695, 2.7, (1.834807, 42.7)),  # 20
    (-15.488, 0.6, (1.84666, 23.9)),
    (-259.494, 2.5, None),
    (0.0, 1.12, (1.5, 60)),
    (0.0, 0.8, (1.55, 70)),
    (0.0, 0.73, None),  # 25
    (0.0, 0.56, (1.5, 60)),
    (0.0, 5.930812, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.129236, -9.15267e-05, -7.44722e-07, -4.48409e-10),
    18: (3.68174, -3.79563e-05, 1.3671e-06, 2.81549e-08),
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
