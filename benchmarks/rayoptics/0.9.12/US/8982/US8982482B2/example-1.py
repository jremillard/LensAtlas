"""US8982482B2/example-1: camera lens, 6 elements, 17.23 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 17.23 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.756, 1.35, (1.48749, 70.23)),  # 1
    (8.748, 2.61, None),
    (18.405, 2.28, (1.834, 37.16)),
    (-18.683, 0.69, (1.56732, 42.82)),
    (47.929, 1.84, None),  # 5
    (0.0, 4.17, None),  # 6: stop
    (-9.799, 0.8, (1.75211, 25.05)),
    (91.681, 5.01, (1.72916, 54.68)),
    (-10.316, 0.13, None),
    (22.803, 3.8, (1.53071, 55.67)),  # 10
    (-63.928, 17.15, None),
    (0.0, 4.05, (1.51633, 64.14)),
    (0.0, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-0.016, -4.37943e-08, 3.51554e-08, 2.38957e-09),
    11: (-27.269, 4.45183e-05, -2.16109e-08, 3.47481e-09),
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
