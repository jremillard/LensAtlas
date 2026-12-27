"""US9201219B2/table-67: camera lens, 10 elements, 90.14 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 90.14 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2000.0, 2.5, (1.7725, 49.6)),  # 1
    (45.692, 11.54, None),
    (59.646, 7.49, (1.72342, 38)),
    (-677.375, 3.02, None),
    (61.512, 11.0, (1.497, 81.6)),  # 5
    (-123.115, 9.62, None),
    (-102.04, 1.8, (1.56732, 42.8)),
    (114.686, 4.26, None),
    (0.0, 7.43, None),  # 9: stop
    (-32.034, 2.0, (1.71736, 29.5)),  # 10
    (362.902, 8.64, (1.497, 81.6)),
    (-32.023, 0.25, None),
    (78.013, 5.85, (1.80139, 45.5)),
    (-125.242, 5.5, None),
    (300.258, 1.65, (1.72825, 28.3)),  # 15
    (59.337, 3.91, None),
    (117.738, 5.3, (1.84666, 23.8)),
    (-79.123, 5.28, None),
    (-64.463, 1.65, (1.69895, 30)),
    (163.152, 68.824788, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.246e-06, 7.829e-11),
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
