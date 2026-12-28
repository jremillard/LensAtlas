"""US8670192B2/example-12: camera lens, 5 elements, 4.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.48 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-20.6485, 1.196, (1.58913, 61.1)),  # 1
    (3.3471, 1.5362, None),
    (6.3853, 3.4856, (1.804, 46.6)),
    (-6.7446, 0.3108, None),
    (0.0, 1.9482, None),  # 5: stop
    (-3.0432, 0.7, (1.61396, 25.5)),
    (6.6761, 0.15, None),
    (4.4417, 1.6444, (1.53389, 56)),
    (-5.2058, 0.2, None),
    (5.7589, 1.6, (1.53389, 56)),  # 10
    (-14.5488, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.4004, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.9095201e-03, -9.1895569e-04, -2.6296197e-04, 9.4757872e-05, 9.9686846e-05, 3.4513061e-05, -4.2988324e-05, -1.4726255e-05),
    7: (-1.0, -1.638106e-03, -1.4354548e-03, -2.329662e-04, 1.112855e-04, 4.360188e-05, -2.1925819e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -4.7519149e-04, 3.463607e-03, 5.7369523e-05, -3.567035e-05, -1.7374296e-05, -2.0736428e-06, -1.4571187e-05, 6.5644194e-06),
    9: (-6.247, -4.7975994e-03, -1.7887832e-04, 5.3864406e-05, 2.9872505e-04, 7.0633891e-05, 3.942206e-05, 0.0, 0.0),
    10: (-1.0, -3.3864288e-03, -4.4627145e-04, -2.5219404e-05, 8.4826557e-06, 3.717596e-05, 4.2070433e-05, 0.0, 0.0),
    11: (-1.0, 2.0681477e-03, 3.658347e-04, -6.6145354e-05, -8.1137367e-05, 1.5699505e-05, 6.884438e-05, 0.0, 0.0),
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
