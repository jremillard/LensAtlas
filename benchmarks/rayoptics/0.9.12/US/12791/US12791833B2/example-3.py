"""US12791833B2/example-3: camera lens, 10 elements, 6.26 mm, f/5.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 6.26 / 5.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.7561, 0.9998, (1.7645, 49.1)),  # 1
    (2.3207, 1.8517, None),
    (-21.5327, 1.0098, (1.43875, 94.66)),
    (8.8335, 2.7316, (2.001, 29.14)),
    (-19.5444, 0.1, None),  # 5
    (6.4997, 0.9998, (1.51823, 58.9)),
    (4.3774, 0.1682, None),
    (11.8373, 1.4966, (2.001, 29.14)),
    (0.0, 0.0998, None),
    (0.0, 0.1, None),  # 10: stop
    (48.0246, 2.0085, (1.7725, 49.6)),
    (-6.5147, 0.1, None),
    (-27.3917, 0.7498, (1.95906, 17.47)),
    (7.1141, 0.2484, None),
    (-48.9174, 2.5882, (1.6968, 55.53)),  # 15
    (-4.0103, 0.7501, (1.89286, 20.36)),
    (-7.3993, 2.5791, None),
    (12.7892, 2.5839, (1.95906, 17.47)),
    (-194.3602, 1.0, None),
    (0.0, 1.0, (1.51633, 64.14)),  # 20
    (0.0, 2.3645, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, -4.0012438e-17, -1.4063586e-03, 9.2715249e-05, -2.2715378e-05, 2.1194175e-06, 3.6953823e-07, -7.6548683e-09, -2.5802761e-09, 2.0559507e-11, 1.0147976e-11, -3.3954051e-14, -2.3904321e-14, 2.9702714e-17, 3.3456716e-17, -9.1638706e-21, -2.5669637e-20, -1.6949606e-24, 8.3162598e-24),
    2: (-1.0, -2.5721647e-16, 2.4985704e-03, -2.4813024e-04, 1.1655798e-04, -9.2038915e-06, -1.4430699e-06, 5.002634e-08, 8.9459093e-09, -1.8789823e-10, -3.2810252e-11, 4.3855529e-13, 7.3935876e-14, -6.0734311e-16, -1.0053359e-16, 4.506131e-19, 7.5719655e-20, -1.3741597e-22, -2.4268766e-23),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
