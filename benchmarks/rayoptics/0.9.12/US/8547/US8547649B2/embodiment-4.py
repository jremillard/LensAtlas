"""US8547649B2/embodiment-4: miniature camera lens, 5 elements, 5.06 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.06 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.83374, 0.516371, (1.535, 56)),
    (-33.5741, 0.390597, None),
    (191.8077, 0.334781, (1.607, 27)),
    (3.482144, 0.11527, None),  # 5
    (5.366991, 0.742505, (1.535, 57)),
    (-12.1643, 0.66271, None),
    (-1.90714, 0.656841, (1.531, 56)),
    (-1.40164, 0.315902, None),
    (4.063234, 1.041432, (1.531, 56)),  # 10
    (1.563888, 0.645652, None),
    (0.0, 0.3, (1.5168, 64.167336)),
    (0.0, 0.566297, None),
    (0.0, 0.318664, (1.5168, 64.167336)),
    (0.0, 0.041506, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.21071, -8.5e-04, -3.68e-03, -6.7e-04, -2.38e-03),
    3: (753.2901, -6.58e-03, -4.1e-04, -2.85e-03, -1.1e-03),
    4: (-1037.23, -1.001e-02, 1.48e-04, 1.259e-03, -3.56e-05),
    5: (-0.15723, -1.2e-04, -4.5e-04, 2.14e-04, 1.6e-04),
    6: (6.331358, 3.7e-07, -4.52e-08, 5.77e-07, 5.18e-07),
    7: (37.21635, -3.22e-09, 3.33e-06, 7.27e-07, 3.23e-08),
    8: (-0.63993, 1.2823e-02, 1.158e-03, 5.54e-04, -2e-04),
    9: (-0.87743, 1.8622e-02, 4.339e-03, 2.01e-04, 1.13e-04),
    10: (-33.4635, -2.305e-02, 9.74e-04, 2.94e-04, -8.2e-05),
    11: (-5.51178, -1.904e-02, 2.127e-03, -2e-04, 4e-06),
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
