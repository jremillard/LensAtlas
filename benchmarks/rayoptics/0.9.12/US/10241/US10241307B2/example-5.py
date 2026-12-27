"""US10241307B2/example-5: telephoto lens, 19 elements, 392.27 mm, f/4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392.27 / 4.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (176.41, 11.8, (1.48749, 70.23)),  # 1
    (7536.733, 56.55, None),
    (73.129, 12.8, (1.43875, 94.66)),
    (259.055, 22.5, None),
    (183.06, 3.8, (1.804, 46.58)),  # 5
    (48.554, 11.0, (1.43875, 94.66)),
    (215.281, 1.77, None),
    (81.117, 12.2, (1.43875, 94.66)),
    (-78.333, 3.0, (1.6968, 55.53)),
    (-2742.043, 24.05, None),  # 10
    (19969.113, 8.0, (1.71736, 29.52)),
    (-41.541, 2.7, (1.90366, 31.32)),
    (-123.414, 3.01, None),
    (0.0, 19.0, None),  # 14: stop
    (242.169, 2.1, (1.8081, 22.76)),  # 15
    (-188.776, 0.85, (1.804, 46.58)),
    (35.654, 27.73, None),
    (33.489, 1.0, (1.92286, 20.88)),
    (26.971, 5.0, (1.48749, 70.23)),
    (-129.495, 3.6, None),  # 20
    (171.575, 3.0, (1.8081, 22.76)),
    (-47.173, 0.9, (1.6968, 55.53)),
    (21.371, 4.15, None),
    (-37.614, 0.95, (1.6968, 55.53)),
    (100.74, 3.45, None),  # 25
    (46.849, 8.0, (1.738, 32.26)),
    (-35.843, 2.5, (1.92286, 20.88)),
    (-77.161, 0.2, None),
    (71.26, 7.5, (1.738, 32.26)),
    (-29.082, 2.3, (1.92286, 20.88)),  # 30
    (-110.729, 33.91, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.8159e-07, -1.14446e-10, -1.72838e-14),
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
