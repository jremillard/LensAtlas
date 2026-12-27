"""US7411746B2/table-19: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.888, 2.86, (1.75593, 50.7)),  # 1: stop
    (105.492, 0.25, None),
    (20.861, 1.1, (1.83481, 42.7)),
    (8.408, 6.37, None),
    (47.737, 1.0, (1.72679, 53.7)),  # 5
    (8.603, 3.47, (1.74004, 30.2)),
    (-103.73, 3.34, None),
    (-16.632, 5.0, (1.77937, 26.6)),
    (-7.6, 1.0, (1.84637, 24.6)),
    (60.572, 3.11, (1.61999, 63.7)),  # 10
    (-18.267, 0.2, None),
    (-222.196, 0.1, (1.52972, 42.7)),
    (-226.265, 3.41, (1.713, 53.9)),
    (-15.007, 36.704329, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.4999e-05, 8.4551e-08),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
