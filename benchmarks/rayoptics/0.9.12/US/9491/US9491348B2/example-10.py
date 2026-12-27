"""US9491348B2/example-10: camera lens, 9 elements, 53.32 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 53.32 / 1.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-49.894, 2.07, (1.592703, 35.4)),  # 1
    (46.919, 9.46, (1.72916, 54.7)),
    (-55.11, 0.3, None),
    (30.404, 1.0, (1.69895, 30.1)),
    (17.548, 7.84, (1.7433, 49.3)),  # 5
    (138.012, 1.7496, None),
    (-407.029, 1.0, (1.497103, 81.6)),
    (20.338, 8.8007, None),
    (0.0, 6.5, None),  # 9: stop
    (48.467, 7.0, (1.882023, 37.2)),  # 10
    (-37.904, 0.1, None),
    (-56.509, 2.0, (1.51823, 59)),
    (34.503, 8.16, None),
    (259.503, 7.0, (1.603111, 60.7)),
    (-16.547, 1.0, (1.75211, 25)),  # 15
    (-176.821, 17.42, None),
    (0.0, 2.0, (1.516798, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.12187e-06, -1.70635e-08, 7.96207e-11, -1.27256e-13),
    8: (0.0, -4.53262e-06, 4.07566e-08, -1.83308e-10, 5.86949e-13),
    10: (0.0, 1.21333e-06, 1.39809e-08, -8.43583e-11, 8.95908e-13),
    11: (0.0, 3.76413e-06, 8.19974e-09, -7.11489e-11, 8.61844e-13),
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
