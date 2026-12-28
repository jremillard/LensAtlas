"""US10156698B2/embodiment-3: wide-angle lens, 6 elements, 2.833 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.833 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.767, 0.975, (1.5, 81.6)),  # 1
    (2.247, 2.65, None),
    (-2.95, 0.651, (1.5, 62.1)),
    (28.246, 0.715, (1.9, 31.3)),
    (-5.469, 0.214, None),  # 5
    (0.0, 0.041, None),  # 6: stop
    (5.498, 1.85, (1.64, 60.2)),
    (-2.453, 0.449, (1.7, 30.1)),
    (6.263, -0.006, None),
    (5.051, 1.549, (1.59, 60.7)),  # 10
    (-3.469, 0.5, None),
    (0.0, 0.4, (1.52, 54.5)),
    (0.0, 3.652, None),
    (0.0, 0.4, (1.52, 54.5)),
    (0.0, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-8.537, 1.16e-03, 2.67e-04, -1.06e-04, 9.95e-06),
    11: (-2.332, -3.89e-03, 2.69e-04, -2.03e-05, 8.35e-07),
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
