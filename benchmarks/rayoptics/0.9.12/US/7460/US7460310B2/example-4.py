"""US7460310B2/example-4: camera lens, 7 elements, 7.85 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.85 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.707, 1.4, (1.883, 40.8)),  # 1
    (6.579, 1.89, None),
    (10.136, 1.7, (1.84666, 23.9)),
    (20.952, 17.64, None),
    (0.0, -0.5, None),  # 5: stop
    (5.165, 2.47, (1.8061, 40.9)),
    (-41.754, 0.21, None),
    (-32.627, 0.61, (1.72825, 28.5)),
    (4.18, 0.6, None),
    (11.169, 0.4, (1.90136, 31.6)),  # 10
    (7.312, 1.62, (1.63854, 55.4)),
    (-22.186, 6.94, None),
    (27.721, 1.45, (1.48749, 70.2)),
    (269.441, 3.97, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 15
    (0.0, 0.509877, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.68232, -1.85834e-06, -8.50891e-08, -4.09423e-09, -5.70978e-12),
    2: (-1.04294, 2.15754e-04, 3.22993e-06, -7.72372e-08, 4.18884e-10),
    6: (-0.397654, 4.83993e-06, 2.44915e-06, -4.14938e-09, 0.0),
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
