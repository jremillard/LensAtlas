"""US10656384B2/embodiment-5: miniature camera lens, 6 elements, 3.099 mm, f/1.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.099 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.275, 0.5, (1.806, 40.93)),  # 1
    (4.295, 0.975, None),
    (6.53, 1.543, (1.651, 21.51)),
    (2.685, 2.73, None),
    (13.808, 4.2, (1.801, 34.97)),  # 5
    (-7.052, 0.781, None),
    (0.0, 3.772, None),  # 7: stop
    (8.723, 1.885, (1.535, 56.12)),
    (-4.376, 0.05, None),
    (-5.417, 0.75, (1.651, 21.51)),  # 10
    (7.278, 0.05, None),
    (5.946, 1.984, (1.535, 56.12)),
    (-6.308, 3.57, None),
    (0.0, 0.71, (1.517, 64.17)),
    (0.0, -0.007322, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.952082, 6.436711e-03, -4.09e-04, 1.66e-05, -5.35e-07),
    4: (-0.670741, 8.8735e-03, -7.72e-04, -1.05e-05, -1.05e-07),
    8: (0.0, -1.54e-05, 4.286e-04, -1.36e-04, 0.0),
    9: (-2.772091, -3.227e-03, -3.44e-04, 3.05e-05, 0.0),
    10: (0.636053, -2.407e-03, -1.85e-04, 1.215e-04, 0.0),
    11: (-2.163589, 1.3969e-03, 8.48e-05, -9.67e-07, 0.0),
    12: (1.912412, 6.602e-04, -2.08e-04, 0.0, 0.0),
    13: (-1.357917, 1.5171e-03, 1.289e-04, 1.03e-05, 0.0),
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
