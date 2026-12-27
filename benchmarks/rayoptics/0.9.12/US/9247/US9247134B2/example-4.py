"""US9247134B2/example-4: camera lens, 8 elements, 23 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 23 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.647, 1.5, (1.48749, 70.45)),  # 1
    (10.469, 11.337, None),
    (-12.55, 6.387, (1.91082, 35.25)),
    (-16.225, 0.2, None),
    (35.186, 4.759, (1.8042, 46.49)),  # 5
    (-19.83, 0.8, (1.84666, 23.78)),
    (-61.072, 0.8, None),
    (0.0, 2.5, None),  # 8: stop
    (203.712, 0.8, (1.497, 81.61)),
    (19.626, 5.908, None),  # 10
    (15.946, 6.031, (1.58313, 59.38)),
    (-22.815, 0.2, None),
    (-643.993, 0.8, (1.70154, 41.15)),
    (10.616, 4.146, (1.497, 81.61)),
    (29.573, 15.833, None),  # 15
    (0.0, 3.0, (1.5168, 64.2)),
    (0.0, 1.003251, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.4034e-05, 3.30155e-08, 0.0),
    12: (0.0, 5.59929e-05, -3.22955e-08, 4.40878e-10),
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
