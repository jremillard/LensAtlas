"""US10168507B2/example-3: camera lens, 9 elements, 45.14 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 45.14 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.462, 4.0, (1.62588, 35.7)),  # 1
    (-182.661, 1.0, None),
    (23.063, 3.75, (1.6727, 32.1)),
    (28.918, 1.5, None),
    (-322749549.102, 1.05, (1.80518, 25.4)),  # 5
    (21.852, 3.74, None),
    (0.0, 2.62, None),  # 7: stop
    (0.0, 4.0, (1.4971, 81.6)),
    (-29.291, 1.31, None),
    (-19.5, 2.01, (1.71736, 29.5)),  # 10
    (19.5, 6.3, (1.883, 40.8)),
    (-17.738, 1.8, None),
    (849.782, 0.9, (1.51633, 64.1)),
    (32.847, 8.65, None),
    (-1045.527, 1.5, (1.651, 56.2)),  # 15
    (16.688, 5.82, (1.57099, 50.8)),
    (-56.915, 19.14, None),
    (0.0, 2.85, (1.51742, 52.4)),
    (0.0, 1.05, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    8: (0.0, 6.7169851e-06, -5.4995424e-06, 2.8902055e-06, -6.8309457e-07, 3.302215e-08, 1.1315671e-08, 6.4881298e-11, -1.3845747e-10, -2.2009918e-11, -3.659909e-13, 1.9083384e-13, 4.258636e-14, 3.7104275e-15, -9.1966616e-17, -7.5111858e-17, -1.4373315e-17, 1.6329594e-18),
    9: (0.0, 1.1952991e-04, -1.9260512e-05, 7.5697161e-06, -1.2354884e-06, 5.2050562e-08, 1.3059173e-08, 2.7059486e-11, -1.5258249e-10, -2.5270746e-11, 9.810509e-13, 2.4844166e-13, 3.9731292e-14, -1.2082214e-15, -7.5385738e-17, -6.5674508e-17, -2.7153187e-18, 7.1031904e-19),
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
