"""US9201219B2/table-55: camera lens, 10 elements, 90.38 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 90.38 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2000.0, 2.5, (1.7433, 49.2)),  # 1
    (46.299, 13.572, None),
    (62.822, 7.666, (1.834, 37.3)),
    (-1465.488, 3.02, None),
    (71.409, 7.181, (1.497, 81.6)),  # 5
    (-125.149, 8.61, None),
    (-96.328, 1.8, (1.64769, 33.8)),
    (188.921, 3.791, None),
    (0.0, 6.967, None),  # 9: stop
    (-34.872, 2.0, (1.62004, 36.3)),  # 10
    (204.907, 8.635, (1.497, 81.6)),
    (-34.89, 2.581, None),
    (141.154, 4.958, (1.6935, 53.2)),
    (-104.307, 9.26, None),
    (-560.621, 1.65, (1.58144, 40.9)),  # 15
    (82.691, 3.097, None),
    (124.997, 5.295, (1.8061, 33.3)),
    (-75.92, 5.914, None),
    (-59.08, 1.65, (1.6398, 34.6)),
    (251.608, 67.441787, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.048e-06, 3.393e-10),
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
