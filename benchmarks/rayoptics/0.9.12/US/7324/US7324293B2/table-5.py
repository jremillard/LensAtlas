"""US7324293B2/table-5: camera lens, 9 elements, 21.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 21.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.02, 1.9, (1.66672, 48.3)),  # 1: stop
    (393.172, 0.1, None),
    (18.258, 0.15, (1.52972, 42.7)),
    (16.938, 1.1, (1.804, 46.6)),
    (7.65, 4.23, None),  # 5
    (25.571, 1.2, (1.7725, 49.6)),
    (10.183, 1.42, None),
    (14.055, 3.28, (1.80518, 25.4)),
    (1551.792, 4.93, None),
    (-6615.794, 2.32, (1.53172, 48.9)),  # 10
    (-17.53, 1.5, (1.80518, 25.4)),
    (43.071, 0.53, None),
    (-255.095, 2.97, (1.497, 81.6)),
    (-11.269, 0.1, None),
    (-91.438, 2.08, (1.6968, 55.5)),  # 15
    (-19.36, 38.516837, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.1989e-05, -3.2959e-08, 1.162e-09),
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
