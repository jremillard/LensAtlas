"""US9239452B2/example-6: camera lens, 12 elements, 12.529 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 12.529 / 1.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (78.727, 4.387, (1.497, 81.6)),  # 1
    (-332.732, 0.1, None),
    (30.485, 1.4, (1.80518, 25.4)),
    (23.0, 6.8, (1.497, 81.6)),
    (164.276, 4.831, None),  # 5
    (-80.98, 1.0, (1.60562, 43.7)),
    (11.585, 3.6, None),
    (-26.317, 1.6, (1.51742, 52.4)),
    (13.913, 3.0, (1.84666, 23.8)),
    (66.148, 22.563, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (19.28, 8.1, (1.48563, 85.2)),
    (-9.2, 1.0, (1.48749, 70.2)),
    (-26.553, 0.549, None),
    (-17.471, 0.8, (1.64769, 33.8)),  # 15
    (-47.226, 7.714, None),
    (12.543, 6.5, (1.56865, 58.6)),
    (-21.43, 2.56, None),
    (-18.96, 1.211, (1.69895, 30.1)),
    (10.17, 0.847, None),  # 20
    (12.543, 4.0, (1.7859, 44.2)),
    (-59.626, 8.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 1.736, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    17: (-0.11511, -1.019e-05, 8.53e-08, -3.145e-11, -9.779e-15, -1.489e-18, -8.572e-23, 3.513e-26, 1.906e-29),
    18: (0.09396, 9.87e-05, -2.35e-07, -1.777e-11, 4.694e-15, 2.46e-18, 7.589e-22, 1.948e-25, 4.604e-29),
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
