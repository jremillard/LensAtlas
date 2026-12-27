"""US8508865B2/table-13: miniature camera lens, 4 elements, 3.761 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.761 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.68, 0.617, (1.544, 56.1)),
    (-6.999, 0.04, None),
    (6.141, 0.3, (1.64, 23.4)),
    (1.981, 0.925, None),  # 5
    (-2.186, 0.563, (1.544, 56.1)),
    (-0.855, 0.113, None),
    (3.87, 0.379, (1.544, 56.1)),
    (0.845, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.613, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0791, -1.0449e-02, -1.4728e-02, -8.19e-02, -2.1841e-02, 0.0),
    3: (-362.19, -1.0333e-01, -1.6554e-01, 1.9559e-01, -1.1266e-01, 0.0),
    4: (0.0, 7.3115e-02, -3.4325e-01, 4.4752e-01, -1.5114e-01, 0.0),
    5: (2.2414, 4.6895e-02, -1.2397e-01, 1.2864e-01, -3.7455e-02, 0.0),
    6: (-0.82612, 1.9291e-02, -1.1704e-01, 1.2465e-01, -6.8965e-02, 1.171e-02),
    7: (-4.2024, -1.2047e-01, 3.287e-02, -3.2419e-03, 2.0755e-02, -6.9888e-03),
    8: (0.71285, -2.0864e-01, 6.6366e-02, 5.5455e-03, -8.1191e-03, 1.1983e-03),
    9: (-6.3027, -1.2492e-01, 5.0391e-02, -1.7038e-02, 3.5303e-03, -4.0044e-04),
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
