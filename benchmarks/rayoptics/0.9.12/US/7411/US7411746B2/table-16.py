"""US7411746B2/table-16: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.707, 2.8, (1.7, 56.5)),  # 1: stop
    (156.586, 0.1, None),
    (24.702, 1.1, (1.83481, 42.7)),
    (9.6, 8.8, None),
    (40.676, 1.0, (1.713, 53.9)),  # 5
    (8.6, 3.39, (1.71879, 29)),
    (-109.468, 4.0, None),
    (-13.645, 2.84, (1.73258, 50.5)),
    (-8.178, 1.0, (1.80482, 25.4)),
    (0.0, 3.19, (1.59851, 59.7)),  # 10
    (-16.989, 0.2, None),
    (-134.928, 0.1, (1.52972, 42.7)),
    (-94.797, 2.78, (1.7725, 49.6)),
    (-15.434, 36.708157, None),
]

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -4.7266e-05, -1.0789e-08),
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
