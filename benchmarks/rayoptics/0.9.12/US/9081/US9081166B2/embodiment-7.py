"""US9081166B2/embodiment-7: camera lens, 11 elements, 1 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 1.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.9369, 0.1314, (1.8042, 46.5)),  # 1
    (-12.1941, 0.0217, None),
    (4.069, 0.0261, (1.5927, 35.4)),
    (1.5139, 0.0725, None),
    (-4.7753, 0.0261, (1.6727, 32.2)),  # 5
    (0.5213, 0.156, (1.80139, 45.4)),
    (-22.4195, 0.0239, None),
    (0.0, 0.0456, None),  # 8: stop
    (-4.3074, 0.0261, (1.48749, 70.4)),
    (0.6309, 0.2434, None),  # 10
    (0.723, 0.0962, (1.58913, 61.3)),
    (-4.5629, 0.0435, None),
    (-2.4077, 0.0261, (1.69895, 30)),
    (0.658, 0.095, None),
    (-188.7289, 0.0569, (2.001, 29.1)),  # 15
    (-1.065, 0.0043, None),
    (0.9587, 0.1364, (2.001, 29.1)),
    (-0.5568, 0.0261, (1.76182, 26.6)),
    (0.337, 0.0933, (1.8042, 46.5)),
    (0.7591, 0.388373, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.66046e-01, -7.5628e-01, 2.19401e+00, 0.0),
    11: (0.0, 3.78057e-01, -5.34753e-01, 0.0, 0.0),
    12: (0.0, 8.69077e-01, -1.13311e+00, 5.25258e+00, -3.60363e+01),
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
