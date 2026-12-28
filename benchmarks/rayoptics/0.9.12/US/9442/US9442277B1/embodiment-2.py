"""US9442277B1/embodiment-2: wide-angle lens, 7 elements, 2.585 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.585 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.262, 0.891, (1.946, 18)),  # 1
    (4.826, 1.292, None),
    (4.508, 0.7, (1.689, 55.7)),
    (2.122, 2.547, None),
    (-58.977, 4.591, (1.845, 23.6)),  # 5
    (-6.502, 2.738, None),
    (0.0, 0.1, None),  # 7: stop
    (11.599, 1.025, (1.804, 46.6)),
    (-10.234, 1.55, None),
    (-20.799, 0.7, (1.946, 18)),  # 10
    (3.697, 2.273, (1.62, 60.3)),
    (-12.895, 0.1, None),
    (6.901, 2.866, (1.59, 67.8)),
    (-50.304, 1.29, None),
    (0.0, 0.5, (1.517, 64.2)),  # 15
    (0.0, 0.838, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.67153, -1.4568e-03, -1.7521e-04, 3.6888e-06, 5.7704e-08, 1.5888e-09, 0.0, 0.0),
    4: (-0.7205, -9.1417e-04, -5.0037e-04, -9.4244e-06, -2.2029e-06, 1.6854e-07, 0.0, 0.0),
    5: (92.047, -9.8243e-04, 1.4368e-05, -9.2388e-06, -1.6429e-07, 2.1511e-09, 0.0, 0.0),
    6: (-0.94196, -1.3107e-04, -3.7994e-05, 1.7528e-06, -4.9129e-08, 1.4625e-10, 0.0, 0.0),
    13: (-2.5726, 1.0139e-04, -3.2644e-05, -1.3386e-06, 1.3595e-07, 4.7623e-09, 1.021e-10, -1.8913e-12),
    14: (-14.44, 1.1978e-03, -9.7322e-05, -5.509e-06, 3.5471e-07, -4.885e-11, 4.8662e-11, 8.4777e-12),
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
