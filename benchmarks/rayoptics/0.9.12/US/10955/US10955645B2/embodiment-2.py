"""US10955645B2/embodiment-2: camera lens, 10 elements, 8.461 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.461 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.251, 0.8, (1.68, 31.4)),  # 1
    (7.71, 1.929, None),
    (10.647, 0.8, (1.535, 55.7)),
    (6.204, 7.466, None),
    (-11.582, 2.934, (1.487, 70.4)),  # 5
    (-24.733, 0.5, None),
    (30.698, 2.817, (1.744, 44.9)),
    (-42.4, 1.332, None),
    (14.92, 4.089, (1.744, 44.9)),
    (-14.92, 1.072, (1.619, 36.5)),  # 10
    (22.998, 1.417, None),
    (0.0, 0.5, None),  # 12: stop
    (26.457, 1.589, (1.616, 60.6)),
    (-89.929, 0.5, None),
    (13.823, 3.989, (1.557, 64.1)),  # 15
    (-7.053, 0.8, (1.755, 27.6)),
    (13.36, 0.5, None),
    (18.824, 2.046, (1.535, 55.7)),
    (-27.161, 2.0, None),
    (0.0, 0.84, (1.517, 64.2)),  # 20
    (0.0, 4.5, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 1.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.80072, 3.4056e-06, -8.8957e-07, 1.0823e-08),
    4: (-0.20624, 4.0646e-05, -2.2767e-06, 2.4602e-07),
    18: (-10.496, -1.1143e-04, 3.933e-06, -1.8848e-07),
    19: (0.0, 1.1815e-04, 3.8633e-05, -7.9393e-07),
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
