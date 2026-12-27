"""US7643228B2/embodiment-16: wide-angle lens, 16 elements, 14.36 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 14.36 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.138, 3.41, (1.78, 50)),  # 1
    (29.278, 11.39, None),
    (61.436, 7.51, (1.6762, 55.7)),
    (69.309, 0.15, None),
    (38.853, 1.8, (1.78, 50)),  # 5
    (16.626, 8.21, None),
    (85.187, 1.8, (1.7968, 48.1)),
    (19.176, 10.53, None),
    (39.587, 2.0, (1.8027, 47.5)),
    (16.153, 7.0, (1.714, 27.8)),  # 10
    (-212.616, 2.56, None),
    (92.281, 8.41, (1.487, 70.4)),
    (-13.937, 1.2, (1.85, 23)),
    (-18.436, 4.5, None),
    (-22.393, 1.2, (1.885, 41)),  # 15
    (-48.515, 1.0, None),
    (0.0, 1.0, None),  # 17: stop
    (32.978, 9.68, (1.8024, 24.3)),
    (-20.944, 1.5, (1.8664, 29.1)),
    (38.45, 0.92, None),  # 20
    (-280.973, 1.2, (1.923, 20.8)),
    (22.614, 0.77, (1.6356, 22.7)),
    (48.384, 0.05, (1.5425, 29)),
    (29.175, 3.89, (1.487, 70.4)),
    (-22.037, 0.2, None),  # 25
    (56.727, 4.65, (1.6236, 60)),
    (-33.222, 38.470974, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 7.5524e-06, 1.0025e-09, -4.2264e-12, 8.3574e-15),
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
