"""US12078781B2/example-3: camera lens, 9 elements, 30.89 mm, f/3.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.89 / 3.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-39.93, 1.5, (1.6935, 53.2)),  # 1
    (15.0, 3.37, None),
    (18.1918, 2.63, (1.92286, 20.88)),
    (-81.2719, 3.0, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.4614, 1.44, (1.8061, 40.73)),
    (-15.0, 1.67, None),
    (-23.7908, 1.0, (1.98613, 16.48)),
    (38.8893, 4.97, (1.497, 81.54)),
    (-11.5847, 0.1, None),  # 10
    (23910.0224, 4.54, (1.83481, 42.74)),
    (-14.9999, 1.5, None),
    (40.2266, 0.7, (2.001, 29.13)),
    (15.0, 12.74, None),
    (-57.7386, 1.11, (1.755, 52.32)),  # 15
    (18.0869, 6.6, (1.85896, 22.73)),
    (-72.8501, 21.12, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, -0.008958, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.4714088e-04, -1.5615669e-05, 4.1506773e-07, -7.6869176e-09, 6.7294383e-11, 2.0356341e-13, -5.8944597e-15),
    2: (0.0, 4.046883e-04, -1.2677685e-05, 1.3238055e-07, 2.9595909e-09, -1.1801299e-10, 1.0898817e-12, 1.2687969e-15),
    6: (0.0, 2.6821123e-04, -1.0047025e-06, 2.1100312e-07, -1.4086352e-08, 2.2172185e-10, -8.4032538e-14, -1.5510424e-14),
    7: (0.0, 5.1191122e-04, 1.3165953e-06, 1.437089e-07, -7.9812603e-09, 6.7894349e-11, 1.2999462e-12, -1.7303065e-14),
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
