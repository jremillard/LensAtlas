"""US7411746B2/table-10: camera lens, 9 elements, 21.6 mm, f/3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 21.6 / 3.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.013, 3.0, (1.65123, 50.7)),  # 1
    (140.405, 0.1, None),
    (19.461, 1.1, (1.883, 40.8)),
    (8.178, 6.91, None),
    (61.28, 1.12, (1.62216, 57.4)),  # 5
    (8.991, 3.81, (1.68167, 29.9)),
    (-70.997, 1.5, None),
    (0.0, 2.0, None),  # 8: stop
    (-17.683, 4.64, (1.71853, 37.9)),
    (-8.6, 1.0, (1.80474, 25.3)),  # 10
    (0.0, 2.71, (1.60388, 60.6)),
    (-14.186, 0.1, None),
    (-72.209, 0.1, (1.52972, 42.7)),
    (-63.226, 2.37, (1.7725, 49.7)),
    (-18.311, 36.694355, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, -2.918e-05, -7.9849e-08),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
