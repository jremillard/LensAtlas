"""US9277106B2/embodiment-1: camera lens, 6 elements, 20.51 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 20.51 / 2.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (236518.2, 0.65, (1.488, 70.44)),  # 1
    (13.68, 2.12, None),
    (22.1, 1.55, (1.773, 49.62)),
    (-46.02, 1.0, None),
    (0.0, 3.02, None),  # 5: stop
    (-7.54, 0.76, (1.821, 24.06)),
    (-16.25, 0.63, None),
    (-22.51, 3.86, (1.729, 54.67)),
    (-10.59, 0.2, None),
    (42.68, 3.4, (1.821, 42.71)),  # 10
    (-18.96, 1.67, None),
    (345.16, 0.85, (1.805, 25.46)),
    (19.628, 19.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.6936, -1.6827e-04, -4.7832e-07, -4.2364e-07, 5.6542e-09),
    7: (0.0, 2.3987e-04, 2.2947e-07, -1.9253e-07, 2.7918e-09),
    10: (0.0, -9.9471e-05, 4.3063e-07, 6.9506e-09, -2.2838e-11),
    11: (0.0, -1.5205e-05, -1.611e-07, 8.2102e-09, 1.5459e-11),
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
