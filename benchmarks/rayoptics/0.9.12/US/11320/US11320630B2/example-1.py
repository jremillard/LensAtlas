"""US11320630B2/example-1: infrared lens, 3 elements, 3.365 mm, f/0.9618. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10000.0  # nm
STOP = 5
EPD = 3.365 / 0.9618

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (20.05, 3.0, 2.585),  # 1
    (7.19, 5.27, None),
    (-16.06, 3.4, 2.585),
    (-14.04, 2.88, None),
    (0.0, 0.39, None),  # 5: stop
    (31.4, 6.08, 2.585),
    (-12.6, 5.5, None),
    (0.0, 1.0, 4.0031),
    (0.0, 0.93, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.87634e-04, -1.7e-05, 1e-06, -2.35619e-08, -5.28028e-28),
    3: (4.95893, -7.12178e-04, -1e-05, -2.223e-07, 2.66781e-08, 0.0),
    4: (0.0, -2.63056e-04, 1.4e-05, -1e-06, 4.79774e-08, 0.0),
    6: (0.0, -2.92952e-04, 1e-06, 0.0, 0.0, 0.0),
    7: (0.0, 9.4e-05, -3e-06, 6.96572e-08, -7.50489e-10, 0.0),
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
