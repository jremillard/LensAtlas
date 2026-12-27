"""US11703666B2/embodiment-4: camera lens, 6 elements, 5.331 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.331 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.544, 1.746, (1.8478, 40.12)),  # 1
    (4.572, 4.619, None),
    (-38.415, 4.8, (1.8081, 22.76)),
    (-15.244, 0.15, None),
    (0.0, 5.093, None),  # 5: stop
    (26.218, 3.338, (1.5925, 66.92)),
    (-11.179, 0.981, None),
    (16.438, 4.8, (1.7292, 54.67)),
    (-10.241, 0.7, (1.7521, 25.05)),
    (9.551, 1.718, None),  # 10
    (9.856, 4.8, (1.618, 63.41)),
    (-166.826, 1.9, None),
    (0.0, 0.9, (1.5163, 64.15)),
    (0.0, 2.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0043221, -1.2567e-03, 4.627e-05, -1.1569e-06, 1.3316e-08),
    2: (-1.0609, -8.0063e-04, 8.8794e-05, -2.804e-06, 6.1943e-08),
    6: (0.0, -2.5227e-05, -6.8084e-07, -9.4821e-09, 6.4165e-10),
    7: (0.0, 1.1878e-04, 5.752e-07, -3.7237e-08, 8.4484e-10),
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
