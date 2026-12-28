"""US11340427B2/table-2: camera lens, 7 elements, 15.488 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 15.488 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-14.494478, 2.371605, (1.613, 37.01)),  # 1
    (-63.149885, 0.261495, None),
    (0.0, 1.802385, None),  # 3: stop
    (34.746436, 4.103308, (1.693, 53.2)),
    (-74.219015, 0.285721, None),  # 5
    (18.289763, 7.07252, (1.497, 81.59)),
    (-18.289763, 2.277053, None),
    (18.581112, 4.773657, (1.593, 67.33)),
    (-11.880198, 0.751239, (1.689, 31.16)),
    (11.880198, 0.452731, None),  # 10
    (12.035616, 3.044081, (1.911, 35.26)),
    (40.715315, 1.599017, None),
    (-13.192815, 0.802963, (1.693, 53.2)),
    (50.505483, 1.5, None),
    (0.0, 0.4, (1.517, 64.2)),  # 15
    (0.0, 2.027862, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.670138, -8.022639e-05, -4.302874e-07, -1.08551e-08, 7.123604e-11, 0.0),
    5: (-8.862262, -2.201658e-05, -1.618435e-07, -8.234636e-09, 9.767447e-11, 0.0),
    13: (-5.956645, -8.492779e-04, 5.495009e-05, -3.232166e-06, 1.033001e-07, -1.285605e-09),
    14: (-16.121277, -3.339555e-04, 3.810517e-05, -1.821911e-06, 3.618848e-08, -6.152127e-11),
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
