"""US11252394B2/embodiment-3: wide-angle lens, 9 elements, 4.4 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 4.4 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.003, 1.75, (2.001, 29.1)),  # 1
    (10.353, 9.81, None),
    (27.827, 0.95, (2.001, 29.1)),
    (10.911, 5.58, None),
    (-14.687, 1.0, (1.9225, 36)),  # 5
    (20.939, 0.65, None),
    (29.084, 2.26, (1.89286, 20.4)),
    (-16.39, 3.71, None),
    (0.0, 8.5, (1.883, 40.8)),
    (0.0, 2.21, None),  # 10
    (0.0, 0.6, None),  # 11: stop
    (571.71, 1.69, (1.5231, 50.8)),
    (-20.256, 2.0, None),
    (0.0, 8.5, (1.883, 40.8)),
    (0.0, 1.42, None),  # 15
    (-56.169, 1.71, (1.43875, 94.7)),
    (-12.502, 0.98, None),
    (-176.273, 2.63, (1.43875, 94.9)),
    (-13.451, 0.5, None),
    (-31.094, 1.2, (2.0054, 27.7)),  # 20
    (26.939, 0.5, None),
    (25.291, 4.73, (1.43875, 94.9)),
    (-9.963, 20.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.70913e-04, -1.4562e-08, -7.58114e-08),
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
