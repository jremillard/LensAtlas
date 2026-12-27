"""US9477081B2/example-4: wide-angle lens, 14 elements, 2.4 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 2.4 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1000.0, 1.362, (1.58913, 61.25)),  # 1
    (13.53995, 3.615, None),
    (23.41074, 0.802, (1.497, 81.54)),
    (5.3714, 3.189, None),
    (-17.51861, 0.802, (1.497, 81.54)),  # 5
    (6.35685, 0.996, None),
    (50.23452, 0.939, (1.92286, 18.9)),
    (14.30412, 3.307, (1.738, 32.26)),
    (-8.91804, 0.252, None),
    (-6.39941, 2.65, (1.7725, 49.6)),  # 10
    (-11.37607, 1.084, None),
    (31.70089, 3.416, (1.804, 46.58)),
    (4.95924, 3.314, (1.59551, 39.24)),
    (-25.9754, 1.002, None),
    (0.0, 0.851, None),  # 15: stop
    (7.5022, 0.76, (1.71299, 53.87)),
    (5.16773, 3.26, (1.497, 81.54)),
    (-11.04697, 0.171, None),
    (21.3561, 0.802, (1.883, 40.76)),
    (5.53129, 2.97, (1.43875, 94.93)),  # 20
    (-15.82839, 0.171, None),
    (7.75467, 3.556, (1.43875, 94.93)),
    (-7.12964, 0.81, (1.883, 40.76)),
    (-14.68923, 1.0, None),
    (0.0, 0.8, (1.51633, 64.14)),  # 25
    (0.0, 3.998, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (-45.188791, 3.3444915e-03, -9.650052e-04, 1.1911617e-04, -6.0616494e-06, -5.030706e-08, 1.0926306e-08, 3.3164664e-10, 5.3416634e-11, -1.1291363e-11, 3.3818303e-13, 5.747317e-15),
    2: (-0.39217937, 3.6885237e-03, -9.9882094e-04, 9.720697e-05, -3.6347312e-06, 3.8176255e-08, -7.3667705e-10, 5.1752922e-10, 2.0885563e-11, -1.3452948e-11, 4.7610892e-13, 1.2443537e-14),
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
