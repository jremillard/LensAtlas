"""US10551597B2/embodiment-1: camera lens, 6 elements, 5.91 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.91 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.58, 0.945, (1.52, 65)),  # 1
    (3.39, 4.005, None),
    (-3.61, 1.88, (1.9, 35)),
    (-4.9, 0.1, None),
    (0.0, 0.085, None),  # 5: stop
    (12.41, 1.646, (1.52, 80)),
    (-9.71, 1.082, None),
    (5.89, 2.453, (1.78, 50)),
    (10.46, 0.419, (1.94, 18)),
    (4.17, 0.734, None),  # 10
    (6.33, 2.832, (1.68, 54)),
    (-46.94, 3.368, None),
    (0.0, 0.8, (1.52, 54.5)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.215, -4.01e-04, -2e-05, -1.22e-05, 2.982e-07),
    12: (-170.0, 1.892e-06, -1.04e-04, -2.94e-06, -2.23e-07),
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
