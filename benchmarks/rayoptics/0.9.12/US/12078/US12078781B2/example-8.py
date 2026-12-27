"""US12078781B2/example-8: camera lens, 9 elements, 30.53 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 30.53 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-32.116, 1.52, (1.85135, 40.1)),  # 1
    (19.2455, 3.12, None),
    (16.4031, 2.73, (1.95906, 17.47)),
    (-343.6089, 3.0, None),
    (0.0, 4.2, None),  # 5: stop
    (-13.6458, 1.44, (1.9515, 29.83)),
    (-15.0001, 0.5, None),
    (-39.1819, 1.0, (2.1042, 17.02)),
    (27.8315, 7.1, (1.497, 81.54)),
    (-11.6736, 0.1, None),  # 10
    (3882.5693, 4.58, (1.755, 52.32)),
    (-15.0, 1.5, None),
    (32.6851, 0.7, (1.95375, 32.32)),
    (15.0001, 13.01, None),
    (114.7218, 1.11, (1.90043, 37.37)),  # 15
    (15.0206, 4.0, (1.95906, 17.47)),
    (51.3398, 22.55, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, -0.052316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.0098274e-03, -3.6799338e-05, 1.2419018e-06, -3.4763597e-08, 6.6909886e-10, -7.4169785e-12, 3.5051332e-14),
    2: (0.0, 1.0030225e-03, -2.6520142e-05, 2.7913087e-07, 1.6248232e-08, -9.6237487e-10, 2.1280573e-11, -1.7683301e-13),
    6: (0.0, 2.7638047e-04, -3.9704334e-06, 4.9361998e-07, -2.6734232e-08, 4.8348746e-10, 9.3699637e-15, -6.8028293e-14),
    7: (0.0, 4.9755792e-04, -2.1885206e-06, 4.1050351e-07, -1.8544479e-08, 2.704501e-10, 7.8257645e-13, -3.9625027e-14),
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
