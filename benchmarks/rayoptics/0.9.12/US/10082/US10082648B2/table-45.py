"""US10082648B2/table-45: camera lens, 6 elements, 6.61 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.61 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.5, 3.537, (1.58313, 59.5)),  # 1
    (2.572, 2.917, None),
    (-7.351, 2.821, (1.55332, 71.7)),
    (-6.5, -0.419, None),
    (0.0, 3.199, None),  # 5: stop
    (20.209, 3.397, (1.59282, 68.6)),
    (-9.695, 0.1, None),
    (10.378, 3.815, (1.59282, 68.6)),
    (-10.378, 1.0, (1.92286, 20.9)),
    (587.159, 0.349, None),  # 10
    (16.685, 2.2, (1.55332, 71.7)),
    (224.469, 3.639, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -6.60222e-04, -3.25902e-05, -1.3879e-06, 1.30847e-07, -3.0064e-09, 2.31405e-11),
    2: (-1.0, -2.24645e-03, 9.65534e-05, -8.11262e-05, 1.33573e-05, -8.61099e-07, 2.38868e-08),
    3: (-1.0, -2.2062e-03, -6.27326e-06, 4.17157e-07, 5.80187e-07, -4.65725e-08, 0.0),
    4: (-1.0, -9.71837e-04, 1.18419e-04, -3.10838e-05, 4.44148e-06, -2.3708e-07, 0.0),
    12: (0.0, -5.74002e-04, 6.78388e-05, -2.25051e-06, -1.01473e-08, 1.55364e-09, 0.0),
    13: (0.0, -1.60217e-03, 1.30989e-04, -1.6697e-06, -1.74956e-07, 6.00202e-09, 0.0),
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
