"""US11320630B2/example-3: infrared lens, 4 elements, 3.355 mm, f/0.832. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10000.0  # nm
STOP = 5
EPD = 3.355 / 0.832

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (11.591, 1.0, 2.585),  # 1
    (6.12, 6.57, None),
    (-12.326, 3.0, 2.585),
    (-11.5, 4.4, None),
    (0.0, 1.7, None),  # 5: stop
    (9.952, 1.8, 2.585),
    (15.611, 3.89, None),
    (10.699, 1.91, 2.585),
    (38.812, 3.47, None),
    (0.0, 1.0, 4.0031),  # 10
    (0.0, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 4.87138e-04, -4.8e-05, 3e-06, -7.84573e-08, 0.0),
    6: (0.0, -6.1e-05, 3e-06, -1.85874e-07, 5.28598e-09, -5.15391e-11),
    9: (0.0, 4.68593e-04, -3.8e-05, 4e-06, -1.47073e-07, 2.33941e-09),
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
