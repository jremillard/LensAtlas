"""US9323033B2/example-5: camera lens, 19 elements, 1 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.3985, 0.52, (1.80518, 25.42)),  # 1
    (13.0658, 2.24, (1.497, 81.54)),
    (-103.1687, 0.02, None),
    (23.0443, 1.06, (1.497, 81.54)),
    (0.0, 0.02, None),  # 5
    (9.6669, 1.23, (1.804, 46.58)),
    (25.8783, 0.21, None),
    (14.3518, 0.19, (1.883, 40.76)),
    (1.8489, 1.08, None),
    (-6.1515, 0.17, (1.883, 40.76)),  # 10
    (8.4209, 0.02, None),
    (4.0719, 1.02, (1.84661, 23.78)),
    (-4.0719, 0.18, (1.83481, 42.73)),
    (29.4407, 9.72, None),
    (0.0, 0.52, None),  # 15: stop
    (0.0, 1.06, (1.80809, 22.76)),
    (-2.9547, 0.46, (1.83481, 42.73)),
    (6.1645, 0.12, None),
    (5.5355, 1.02, (1.58313, 59.46)),
    (-29.4665, 0.35, None),  # 20
    (6.5607, 0.21, (1.85026, 32.27)),
    (3.7333, 1.24, (1.51823, 58.9)),
    (-10.7349, 0.35, None),
    (-11.0626, 0.47, (1.90366, 31.32)),
    (-116.1853, 2.1, None),  # 25
    (14.5581, 1.19, (1.48749, 70.23)),
    (-4.4248, 0.22, (1.92286, 20.88)),
    (-8.8263, 0.12, None),
    (7.4027, 1.46, (1.58313, 59.46)),
    (-5.4781, 0.36, None),  # 30
    (-6.3354, 0.23, (1.83481, 42.73)),
    (6.3354, 1.3, (1.61293, 37)),
    (-4.7675, 2.39, None),
    (0.0, 4.92, (1.70155, 41.1)),
    (0.0, 1.58, (1.51632, 64)),  # 35
    (0.0, 0.01, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    19: (-10.4426953, 4.8460167e-08, 7.7034108e-03, 6.7527932e-06, -5.2422972e-04, -4.7376882e-04, 1.5389688e-04, 2.4329643e-04, -2.0141894e-04, 4.4337755e-05, 4.8302772e-05, -5.8350259e-05, 2.8899233e-05, -7.0672907e-06, 6.9986406e-07),
    20: (-1.14511685, -7.9453365e-07, -1.2117326e-04, 9.6892585e-04, -3.1309167e-03, 5.3985799e-03, -5.3448432e-03, 2.9236393e-03, -6.6454325e-04, -4.9785063e-05, -3.3958655e-05, 8.8759532e-05, -4.1469155e-05, 7.97905e-06, -5.4817106e-07),
    29: (-3.4189677, 1.0371396e-07, -2.3512464e-04, 1.2142281e-03, -8.4563489e-04, 6.7503762e-05, 1.7498575e-04, -3.0378715e-05, -4.154168e-05, 2.0122319e-05, -3.1687705e-06, 6.2972081e-07, -3.4835154e-07, 8.4777191e-08, -6.9521803e-09),
    30: (-2.482765, 6.7539606e-08, 2.5933557e-04, 4.2723711e-05, -5.478564e-06, 9.6153722e-06, -8.3475045e-06, 5.5453258e-06, -2.7479561e-06, 1.1437219e-06, -4.4551937e-07, 1.5278838e-07, -3.8250277e-08, 5.7428089e-09, -3.7904178e-10),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
