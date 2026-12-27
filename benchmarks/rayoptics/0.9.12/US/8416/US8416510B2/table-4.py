"""US8416510B2/table-4: wide-angle lens, 6 elements, 2.817 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 2.817 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.478, 1.0, (1.58913, 61.2)),  # 1
    (5.358, 1.7018, None),
    (16.801, 0.65, (1.53116, 56)),
    (2.94, 2.6074, None),
    (-9.328, 2.0592, (1.6205, 45)),  # 5
    (-8.076, 1.1813, None),
    (0.0, 0.0, None),  # 7: stop
    (5.077, 3.3515, (1.53116, 56)),
    (-4.618, 0.1, None),
    (11.615, 2.52, (1.6968, 55.5)),  # 10
    (-2.786, 0.55, (1.80518, 25.5)),
    (27.544, 0.8, None),
    (0.0, 0.8, (1.51633, 64.1)),
    (0.0, 2.6363, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (12.46419, -8.612551e-04, 1.542889e-04, -7.449463e-06, 1.534822e-07),
    4: (0.07844385, -1.973235e-03, -6.021815e-05, 0.0, 0.0),
    5: (0.3544, -6.79285e-03, -1.13084e-04, 5.58445e-05, -2.534975e-06),
    6: (-0.2899, -2.2347e-03, 3.5969e-04, 1.26432e-05, 3.39869e-06),
    8: (-0.0553, -9.79391e-05, 5.1141e-04, -2.04014e-05, -2.01681e-06),
    9: (0.0, 3.38266e-03, 3.97359e-04, -3.57221e-06, 3.603303e-06),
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
