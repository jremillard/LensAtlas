"""US10295799B2/example-15: camera lens, 4 elements, 6.37 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.37 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.5, 2.6, (1.804, 46.58)),  # 1
    (0.0, 0.4, None),
    (-4.0654, 0.8, (1.6336, 23.61)),
    (6.1107, 0.5363, None),
    (0.0, 0.45, None),  # 5: stop
    (35.9379, 2.1066, (1.53114, 55.44)),
    (-3.5571, 0.2, None),
    (8.9245, 1.8, (1.804, 46.58)),
    (0.0, 0.1846, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 5.8646, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05),
    4: (-1.0, 2.3867273e-02, -1.0770269e-01, 2.535741e-01, -2.8950542e-01, 1.6643583e-01, -3.7435977e-02),
    6: (-1.0, -9.3656196e-03, 4.6123315e-02, -9.8889895e-02, 9.2352661e-02, -4.1509573e-02, 7.4171151e-03),
    7: (-1.0, -5.4272634e-04, -4.5619504e-03, 1.4836479e-03, -1.4363318e-03, 2.8801713e-04, -1.7782189e-05),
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
print(json.dumps(out))
