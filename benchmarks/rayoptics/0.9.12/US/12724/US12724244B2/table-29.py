"""US12724244B2/table-29: camera lens, 7 elements, 7.956 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 7.956 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.8156, 1.5, (1.57, 56.13)),  # 1
    (6.2517, 3.956, None),
    (-10.4538, 1.0, (1.66, 35.48)),
    (16.1095, 1.4282, None),
    (48.1804, 4.574, (1.57, 71.3)),  # 5
    (-12.6206, 0.0999, None),
    (16.0907, 2.9736, (1.91, 35.25)),
    (-218.8028, 5.1905, None),
    (0.0, 0.6543, None),  # 9: stop
    (12.0942, 2.0197, (1.95, 17.94)),  # 10
    (5.482, 4.355, (1.7, 51.12)),
    (-31.7917, 2.4689, None),
    (42.1062, 3.0003, (1.59, 61.31)),
    (19.8152, 1.0347, None),
    (0.0, 0.5, (1.52, 64.2)),  # 15
    (0.0, 1.6, None),
    (0.0, 0.5, (1.52, 64.2)),
    (0.0, 0.1294, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    13: (12.7937, -1.3754e-03, -2.0363e-05, 6.9953e-06, -9.1071e-07, 5.9951e-08, -2.1341e-09, 4.7852e-11, -1.23294e-12, 2.39836e-14),
    14: (-9.5517, -1.4524e-03, -9.0469e-06, 2.2139e-06, -1.6022e-07, -6.4973e-10, 5.1006e-10, -1.8092e-11, 6.49965e-14, 3.79325e-15),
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
