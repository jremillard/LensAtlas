"""US10955645B2/embodiment-1: camera lens, 10 elements, 8.472 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.472 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.324, 0.982, (1.688, 50.1)),  # 1
    (7.212, 2.096, None),
    (9.0, 1.339, (1.535, 55.7)),
    (4.905, 4.441, None),
    (-22.881, 0.8, (1.487, 70.4)),  # 5
    (-64.146, 0.5, None),
    (22.763, 1.991, (1.753, 29.5)),
    (-7222.532, 3.669, None),
    (23.501, 1.953, (1.744, 44.9)),
    (-23.501, 0.8, (1.637, 34.7)),  # 10
    (19.608, 0.544, None),
    (0.0, 0.955, None),  # 12: stop
    (11.729, 2.49, (1.664, 53.1)),
    (-22.324, 0.809, None),
    (23.511, 2.813, (1.62, 60.3)),  # 15
    (-9.497, 0.8, (1.755, 27.6)),
    (18.479, 0.844, None),
    (126.647, 1.645, (1.535, 55.7)),
    (-21.754, 2.0, None),
    (0.0, 0.84, (1.517, 64.2)),  # 20
    (0.0, 7.0, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.189, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.2311, -1.4323e-05, -2.4921e-06, -1.581e-08),
    4: (-0.56174, 1.8971e-04, -2.3359e-06, -1.0542e-08),
    18: (-325.25, -2.2475e-04, 1.9005e-06, -2.2281e-07),
    19: (0.0, 3.9989e-04, 6.2943e-06, -1.2174e-08),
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
