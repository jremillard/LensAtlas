"""US11822060B2/table-1: camera lens, 5 elements, 17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (0.0, 2.525, (1.723, 29.5)),
    (0.0, 2.525, (1.723, 29.5)),
    (0.0, 1.0, None),
    (4.54, 1.968, (1.537, 55.7)),  # 5
    (-11.6, 0.058, None),
    (321.87, 1.03, (1.621, 26)),
    (3.51, 1.252, None),
    (4.11, 1.074, (1.679, 19.2)),
    (12.66, 0.1, None),  # 10
    (10.14, 0.447, (1.621, 26)),
    (2.75, 1.342, None),
    (6.25, 0.804, (1.547, 56.1)),
    (27.56, 7.567, None),
    (0.0, 0.188, (1.519, 64.2)),  # 15
    (0.0, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.68631, -3.7e-04, 1e-05, 0.0, 0.0, 0.0),
    6: (-3.34166, -1.05e-03, 3e-05, 0.0, 0.0, 0.0),
    7: (-100.0, 2.04e-03, -2.1e-04, 0.0, 0.0, 0.0),
    8: (-0.9279, 4.54e-03, -5e-05, 2e-05, 0.0, 0.0),
    9: (-0.93164, 3.83e-03, -3.4e-04, 1e-05, 0.0, 0.0),
    10: (-5.00987, 4.22e-03, -5.3e-04, 5e-05, 0.0, 0.0),
    11: (2.54991, 3.66e-03, 9e-05, -8e-05, 2e-05, 0.0),
    12: (-1.09767, 8.36e-03, -5.8e-04, -2.2e-04, -4e-05, 3e-05),
    13: (-1.62797, 7.42e-03, -3e-04, -1.3e-04, -2e-05, 0.0),
    14: (-22.9438, 5.35e-03, 1.7e-04, -5e-05, -3e-05, 0.0),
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
