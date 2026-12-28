"""US11829005B2/embodiment-1: wide-angle lens, 8 elements, 2.757 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 2.757 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.698062, 0.6, (1.713, 53.87)),  # 1
    (3.149247, 1.805832, None),
    (4.729328, 0.5, (1.808, 40.92)),
    (2.12346, 1.511239, None),
    (29.4562, 1.39503, (1.911, 35.26)),  # 5
    (-4.267443, 0.5, (1.607, 56.66)),
    (-14.060062, 0.8, None),
    (0.0, 0.6, None),  # 8: stop
    (9.095274, 1.311782, (1.774, 49.6)),
    (-8.748841, 0.1, None),  # 10
    (17.619924, 1.758061, (1.593, 68.53)),
    (-3.03321, 0.5, (1.785, 25.72)),
    (13.527142, 0.989673, None),
    (4.848865, 2.128383, (1.497, 81.52)),
    (-13.188461, 0.3, None),  # 15
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 2.699818, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.461678, -1.973816e-03, -1.092328e-03, 1.300557e-04, -5.286833e-06, 2.903912e-20),
    4: (-0.76878, 3.904268e-03, -2.233602e-03, 2.748518e-04, -1.757353e-05, 3.147059e-22),
    9: (6.197226, 4.309783e-03, 7.059398e-04, 1.057363e-04, -8.207393e-06, -3.81563e-22),
    10: (-47.876973, -5.137853e-03, 3.275222e-03, -4.620961e-04, 9.393574e-05, -1.182229e-21),
    14: (-0.73631, -2.797389e-03, 1.474756e-04, -7.219679e-06, -1.748435e-07, 5.586896e-20),
    15: (1.668835, 2.458659e-03, -6.260831e-05, -1.485496e-06, -2.451171e-07, 2.566115e-20),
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
