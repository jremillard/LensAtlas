"""US6999242B2/example-8: camera lens, 6 elements, 6.24 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.24 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-408.296, 1.3, (1.7725, 49.6)),  # 1
    (5.731, 1.11, None),
    (6.705, 2.0, (1.84666, 23.8)),
    (9.956, 6.61, None),
    (0.0, 0.7, None),  # 5: stop
    (37.724, 1.6, (1.6968, 55.5)),
    (-11.263, 0.15, None),
    (4.068, 1.9, (1.6968, 55.5)),
    (-10.353, 0.5, (1.64769, 33.8)),
    (3.02, 4.3, None),  # 10
    (130.261, 1.8, (1.60311, 60.6)),
    (-8.133, 1.75, None),
    (0.0, 2.7, (1.51633, 64.2)),
    (0.0, 1.16997, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.98834, 1.10448e-03, 6.36136e-06, -1.55169e-07),
    6: (-110.342, -1.46479e-04, 2.09594e-05, -3.06969e-06),
    8: (-0.330676, 4.58158e-04, 3.2558e-06, 2.67999e-06),
    11: (0.0, -9.13704e-04, 2.07821e-05, -7.46835e-07),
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
