"""US7835084B2/example-2: camera lens, 12 elements, 4.65 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 4.65 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.567, 2.0, (1.92286, 18.9)),  # 1
    (30.279, 6.36, (1.772499, 49.6)),
    (892.141, 0.2, None),
    (25.134, 3.3, (1.882997, 40.8)),
    (51.742, 0.7, None),  # 5
    (54.85, 0.7, (1.882997, 40.8)),
    (6.657, 2.93, None),
    (197.107, 0.65, (1.834, 37.2)),
    (15.315, 1.25, None),
    (-38.282, 0.65, (1.834, 37.2)),  # 10
    (30.242, 0.67, None),
    (17.313, 1.91, (1.92286, 18.9)),
    (-71.811, 22.64, None),
    (0.0, 1.75, None),  # 14: stop
    (8.469, 3.23, (1.583126, 59.4)),  # 15
    (-58.64, 0.27, None),
    (12.433, 1.87, (1.583126, 59.4)),
    (105.804, 0.6, (1.8061, 33.3)),
    (7.147, 6.68, None),
    (13.115, 3.83, (1.583126, 59.4)),  # 20
    (-7.443, 0.6, (1.84666, 23.9)),
    (-13.364, 6.52, None),
    (0.0, 2.39, (1.51633, 64.1)),
    (0.0, 1.613029, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.4941, 2.43944e-04, 4.36627e-07, -1.68648e-08, -2.69631e-11),
    17: (1.10014, -2.76395e-04, -4.48472e-06, 7.67186e-08, -1.81361e-10),
    20: (1.10501, -1.1413e-04, 1.10058e-06, -3.12154e-08, 0.0),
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
