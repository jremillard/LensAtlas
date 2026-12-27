"""US9491348B2/example-6: camera lens, 10 elements, 46.35 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 46.35 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2222.85, 1.0, (1.7433, 49.3)),  # 1
    (75.242, 3.58, None),
    (-41.57, 1.43, (1.75211, 25)),
    (76.896, 4.79, (1.910822, 35.3)),
    (-41.793, 0.1, None),  # 5
    (42.193, 1.0, (1.6727, 32.2)),
    (25.731, 6.75, (1.72903, 54)),
    (-84.678, 1.0, None),
    (0.0, 3.5, None),  # 9: stop
    (1136.621, 1.0, (1.496997, 81.6)),  # 10
    (20.997, 15.76, None),
    (59.669, 5.0, (1.72903, 54)),
    (-41.511, 1.92, None),
    (33.735, 5.0, (2.001, 29.1)),
    (25.035, 4.85, None),  # 15
    (-59.23, 1.0, (1.69895, 30.1)),
    (34.704, 4.83, (1.496997, 81.6)),
    (-108.47, 13.89, None),
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.27634e-05, -6.19379e-09, 6.59861e-12, 2.8e-14),
    8: (0.0, -3.06369e-06, 5.58394e-09, 4.37443e-12, -7.35666e-15),
    12: (0.0, -3.42776e-06, -1.06471e-08, 5.8291e-11, -2.19697e-13),
    13: (0.0, 9.80429e-07, -2.22406e-08, 1.06206e-10, -3.39691e-13),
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
