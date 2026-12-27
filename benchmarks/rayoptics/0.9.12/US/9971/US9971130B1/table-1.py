"""US9971130B1/table-1: miniature camera lens, 2 elements, 2.363 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 2.363 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8197, 0.9361, (1.4925, 59.37)),  # 1
    (-2.9142, -0.0098, None),
    (0.0, 0.3112, None),  # 3: stop
    (41.6552, 0.5748, (1.4925, 59.37)),
    (-3.6837, 0.9397, None),  # 5
    (0.0, 0.5, (1.5231, 54.49)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.3084, -4.65e-02, 3.658e-01, -2.2675e+00, 4.7485e+00),
    2: (-9.6766, 1.544e-01, -2.4859e+00, 3.98522e+01, -2.197646e+02),
    4: (10902.9874, 3.358e-01, 2.2129e+00, -2.35445e+01, 7.49136e+01),
    5: (35.6829, 4.285e-01, 2.355e-01, 1.415e+00, -5.681e+00),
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
