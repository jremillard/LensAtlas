"""US10302907B2/example-3: camera lens, 4 elements, 7.94 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.94 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.2875, 3.3, (1.88154, 31.31)),  # 1
    (0.0, 0.46, None),
    (-3.9756, 0.8, (1.61351, 23.61)),
    (3.3376, 0.4, None),
    (0.0, 0.15, None),  # 5: stop
    (5.2917, 2.8, (1.52316, 55.44)),
    (-7.524, 0.2, None),
    (4.2916, 2.3, (1.52316, 55.44)),
    (0.0, 0.05, None),
    (0.0, 1.0, (1.50992, 64.2)),  # 10
    (0.0, 3.7346, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.6062352e-03, -2.050126e-04, 0.0),
    4: (0.0, -2.0353103e-03, 1.4977116e-03, 0.0),
    6: (0.0, -2.6173672e-03, 2.1443417e-04, 1.327489e-04),
    7: (0.0, -1.1121173e-03, -6.6522439e-04, 8.0252536e-05),
    8: (0.0, -3.2497701e-03, 0.0, 0.0),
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
