"""US9726867B2/example-3: wide-angle lens, 10 elements, 4.15 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 4.15 / 1.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.6109, 1.1, (1.58313, 59.38)),  # 1
    (13.8811, 5.1479, None),
    (54.522, 1.1, (1.62041, 60.29)),
    (10.2456, 9.3591, None),
    (-25.6499, 4.6054, (1.59522, 67.74)),  # 5
    (17.1941, 4.0501, (1.738, 32.26)),
    (-257.1314, 15.1567, None),
    (0.0, 7.9636, None),  # 8: stop
    (12.9349, 3.1313, (1.497, 81.61)),
    (-311.8984, 0.6768, None),  # 10
    (45.6652, 0.7624, (1.48749, 70.23)),
    (9.9025, 4.9423, (1.497, 81.54)),
    (-15.4488, 0.2585, None),
    (39.0656, 2.2483, (1.801, 34.97)),
    (7.4553, 3.6807, (1.497, 81.54)),  # 15
    (-30.2999, 0.7395, None),
    (134.5225, 3.5815, (1.48749, 70.23)),
    (40.2076, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 2.9667, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    9: (-0.42182936, -4.3996971e-05, 3.7835462e-06, 3.8817849e-06, -1.8838967e-06, 2.6303017e-07, -8.1721041e-09, -1.2541756e-09),
    10: (-47.443129, 1.858564e-04, -2.3767054e-05, 9.438347e-06, -1.3218988e-06, -5.5573829e-08, 2.7717808e-08, -2.4435784e-09),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
