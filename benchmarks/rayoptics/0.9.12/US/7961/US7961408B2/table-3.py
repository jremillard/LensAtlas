"""US7961408B2/table-3: wide-angle lens, 5 elements, 2.278 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.278 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.571, 0.5, (1.543, 55.5)),  # 1
    (1.861, 0.717, None),
    (9.888, 1.741, (1.607, 27)),
    (3.463, 0.177, None),
    (6.38, 1.954, (1.744, 44.9)),  # 5: stop
    (-2.663, 0.196, None),
    (4.453, 2.37, (1.696, 55.4)),
    (-2.4, 0.7, (1.846, 23.8)),
    (-498.956, 0.84, None),
    (0.0, 0.3, (1.517, 64.1)),  # 10
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (330.27761, 6.34e-03, -3.4e-04),
    2: (0.71282, -5.19e-03, 0.0),
    3: (-181.15144, -7.71e-03, -6.06e-03),
    4: (4.10321, -2.015e-02, -1.99e-03),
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
