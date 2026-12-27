"""US11841486B2/example-4: camera lens, 12 elements, 48.495 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 48.495 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-184.15927, 2.4, (1.8, 29.84)),  # 1
    (62.61647, 4.878, None),
    (98.51388, 6.313, (1.98613, 16.48)),
    (4034.13252, 1.1, None),
    (63.34975, 10.2, (1.59282, 68.62)),  # 5
    (-296.07052, 0.2, None),
    (44.03004, 10.25, (1.59282, 68.62)),
    (795.08982, 0.2, None),
    (34.85519, 7.91, (1.8707, 40.73)),
    (121.35104, 1.5, (1.89286, 20.36)),  # 10
    (41.54155, 2.5, None),
    (103.4707, 1.5, (1.85896, 22.73)),
    (22.43821, 7.0, None),
    (0.0, 10.1, None),  # 14: stop
    (-23.29314, 1.11, (1.5927, 35.31)),  # 15
    (23.13973, 7.642, (1.883, 39.22)),
    (-49.13842, 0.5, None),
    (-31.45625, 2.2, (1.68948, 31.02)),
    (-35.4424, 0.1, None),
    (57.70265, 8.669, (1.883, 39.22)),  # 20
    (-29.44571, 1.21, (1.5927, 35.31)),
    (455.30805, 14.402, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    18: (0.0, -4.1880254e-05, 2.2277957e-05, -1.0486644e-06, -6.07747e-07, 6.5534778e-08, 9.8049532e-09, -1.386658e-09, -9.2054942e-11, 1.618489e-11, 4.5994752e-13, -1.1024413e-13, -7.7379704e-16, 4.208562e-16, -2.3252064e-18, -7.7399797e-19, 8.456707e-21, 4.099144e-22),
    19: (0.0, -1.8080969e-05, 1.7658879e-05, -1.2728716e-06, -2.8821944e-07, 3.8775713e-08, 3.299597e-09, -5.0968526e-10, -2.6981943e-11, 3.7414083e-12, 1.6196819e-13, -1.4531348e-14, -6.8886559e-16, 1.7953337e-17, 1.8140969e-18, 5.597023e-20, -2.1514981e-21, -1.5749796e-22),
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
