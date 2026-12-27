"""US12019232B2/table-7: miniature camera lens, 2 elements, 0.431 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.0
STOP = 1
EPD = 0.431 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.036238, None),  # 1: stop
    (-1.390305, 0.299434, (1.851, 40.1)),
    (-0.337879, 0.014941, None),
    (3.69432, 0.287934, (1.693, 53.2)),
    (10.089118, 0.0414, None),  # 5
    (0.0, 0.21, (1.517, 64.21)),
    (0.0, 0.116526, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-31.502214, -7.947864e+00, -6.07916e+02, 2.362574e+04, 2.007734e+06, -3.456522e+07),
    3: (-6.238409, -1.488791e+01, 5.136952e+01, 2.634288e+03, -8.192043e+04, 7.104203e+05),
    4: (48.997994, 1.455697e+00, -4.348394e+00, -4.864979e+01, 9.608992e+01, 4.749488e+03),
    5: (-41.511618, 4.789144e+00, -2.593538e+01, -2.827323e+01, 2.818327e+02, 1.520219e+03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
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
