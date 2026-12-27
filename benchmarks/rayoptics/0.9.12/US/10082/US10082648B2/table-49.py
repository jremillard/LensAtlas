"""US10082648B2/table-49: camera lens, 6 elements, 6.38 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.38 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.7, 3.2, (1.58313, 59.5)),  # 1
    (2.239, 2.709, None),
    (-6.726, 1.85, (1.8208, 42.7)),
    (-6.702, -0.304, None),
    (0.0, 2.427, None),  # 5: stop
    (20.061, 3.286, (1.55032, 75.5)),
    (-8.185, 0.1, None),
    (9.794, 3.852, (1.65844, 50.9)),
    (-9.794, 0.7, (1.94595, 18)),
    (-855.909, 0.359, None),  # 10
    (13.728, 1.743, (1.55332, 71.7)),
    (61.506, 3.633, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -4.78259e-04, -1.73307e-05, -5.70212e-06, 4.02511e-07, -1.01861e-08, 9.41926e-11),
    2: (-1.0, -1.45649e-03, 1.00529e-03, -5.02109e-04, 9.37772e-05, -7.33965e-06, 2.0337e-07),
    3: (-1.0, -3.04409e-03, 2.82701e-04, -1.20934e-04, 2.02118e-05, -1.31318e-06, 0.0),
    4: (-1.0, -1.69283e-03, 2.58587e-04, -9.22176e-05, 1.5089e-05, -9.29631e-07, 0.0),
    12: (0.0, -1.15075e-03, 1.08111e-04, -5.85477e-06, 1.12073e-07, 0.0, 0.0),
    13: (0.0, -2.19775e-03, 2.12333e-04, -9.74758e-06, 1.73312e-07, 0.0, 0.0),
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
