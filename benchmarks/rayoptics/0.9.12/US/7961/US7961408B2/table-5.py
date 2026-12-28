"""US7961408B2/table-5: wide-angle lens, 5 elements, 1.933 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.933 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.72, 0.5, (1.485, 70.1)),  # 1
    (1.472, 1.25, None),
    (2.243, 0.67, (1.8, 40.8)),
    (1.615, 0.41, None),
    (11.394, 1.93, (1.697, 55.4)),  # 5: stop
    (-1.95, 0.16, None),
    (4.549, 1.78, (1.697, 55.4)),
    (-2.0, 0.5, (1.847, 23.8)),
    (-30.882, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-93.51297, 1.29e-03, 4e-05),
    2: (-0.84112, 3.64e-03, 3.12e-03),
    3: (-0.94697, -1.272e-02, -2.689e-02),
    4: (0.86575, -2.96e-02, -4.753e-02),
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
