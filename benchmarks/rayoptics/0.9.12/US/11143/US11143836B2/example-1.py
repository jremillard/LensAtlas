"""US11143836B2/example-1: wide-angle lens, 11 elements, 7.54 mm, f/3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 7.54 / 3.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.4169, 1.25, (1.497, 81.61)),  # 1
    (22.56, 0.95, None),
    (22.7094, 1.269, (1.497, 81.61)),
    (8.1063, 5.445, None),
    (74.1814, 1.269, (1.497, 81.61)),  # 5
    (8.7017, 4.19, None),
    (14.2495, 1.363, (1.95375, 32.32)),
    (20.5557, 11.339, None),
    (11.2431, 3.047, (1.59201, 67.02)),
    (-57.3557, 0.0, None),  # 10
    (0.0, 2.976, None),  # 11: stop
    (-75.0514, 0.8, (1.755201, 27.5795)),
    (7.3021, 3.415, (1.497, 81.61)),
    (-14.6233, 0.431, None),
    (14.5424, 2.062, (1.92286, 20.88)),  # 15
    (-13.5782, 0.1, None),
    (-19.1441, 1.256, (1.497, 81.61)),
    (-9.2012, 0.9, (1.84666, 23.78)),
    (10.424, 2.28, None),
    (21.9579, 1.869, (1.59201, 67.02)),  # 20
    (-80.0, 8.788, None),
    (0.0, 0.020401, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.59777e-05, 3.95992e-07, -5.93608e-09, 6.2608e-12),
    6: (0.0, -1.80789e-04, -2.49179e-06, 8.78091e-09, -8.01188e-10),
    9: (0.0, 1.14409e-05, 1.0827e-06, 1.5449e-07, 0.0),
    10: (0.0, 2.24748e-04, 2.44633e-06, 2.5133e-07, 0.0),
    20: (0.0, 1.60635e-04, 1.12852e-06, 4.45422e-08, 0.0),
    21: (0.0, 2.24457e-04, 2.14617e-07, 7.22202e-08, 0.0),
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
