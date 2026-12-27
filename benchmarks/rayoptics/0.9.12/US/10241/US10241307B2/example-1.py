"""US10241307B2/example-1: telephoto lens, 19 elements, 391.7 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 391.7 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (222.316, 7.6, (1.48749, 70.23)),  # 1
    (-16370.0, 25.0, None),
    (71.637, 14.7, (1.43875, 94.66)),
    (436.801, 31.26, None),
    (218.528, 2.0, (1.804, 46.58)),  # 5
    (49.276, 13.2, (1.43875, 94.66)),
    (-374.781, 0.3, None),
    (63.635, 8.0, (1.43875, 94.66)),
    (-5376.103, 1.6, (1.6968, 55.53)),
    (91.169, 18.78, None),  # 10
    (-566.763, 7.5, (1.71736, 29.52)),
    (-56.933, 2.5, (1.91082, 35.25)),
    (-156.201, 10.0, None),
    (0.0, 19.0, None),  # 14: stop
    (210.469, 2.1, (1.8081, 22.76)),  # 15
    (-148.471, 0.85, (1.83481, 42.73)),
    (36.03, 28.55, None),
    (34.126, 1.0, (1.92286, 20.88)),
    (26.773, 5.0, (1.48749, 70.23)),
    (-111.158, 3.6, None),  # 20
    (176.785, 3.0, (1.8081, 22.76)),
    (-48.156, 0.9, (1.6968, 55.53)),
    (21.802, 4.16, None),
    (-37.048, 0.9, (1.6968, 55.53)),
    (82.86, 3.3, None),  # 25
    (48.468, 6.7, (1.6727, 32.1)),
    (-31.215, 2.5, (1.92286, 20.88)),
    (-64.693, 0.2, None),
    (63.261, 8.78, (1.738, 32.26)),
    (-28.147, 2.0, (1.92286, 20.88)),  # 30
    (-82.497, 34.23, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.07e-08, -3.01e-12, 9.1005e-17, 1e-20),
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
