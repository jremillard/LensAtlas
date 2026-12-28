"""US9507127B2/example-19: camera lens, 7 elements, 4.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.0106, 0.9, (1.5891, 61.1)),  # 1
    (3.8293, 2.8, None),
    (-31.0317, 3.5, (1.9037, 31.3)),
    (-12.1936, 0.3, None),
    (14.4831, 2.104, (1.5316, 55.5)),  # 5
    (-26.9416, 0.2, None),
    (0.0, 0.7482, None),  # 7: stop
    (-7.9475, 0.8, (1.6335, 23.6)),
    (-220.9192, 0.7558, None),
    (-83.0874, 2.8242, (1.5316, 55.5)),  # 10
    (-7.8131, 0.2, None),
    (5.8685, 4.2097, (1.618, 63.3)),
    (-9.0197, 0.88, None),
    (-5.3751, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.97983, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-0.34193279, -6.3771972e-04, 1.6370081e-05, -4.9800689e-06, -8.9123527e-08, 5.890088e-09, 2.985906e-09, 8.4762777e-10, -8.0185639e-11, 5.586926e-13),
    6: (11.006027, -1.6809586e-03, -1.2042583e-04, 6.5197806e-07, 5.0089674e-07, 1.1268365e-07, 1.1598765e-08, -1.4973251e-09, -1.038491e-10, 8.0636783e-12),
    8: (-0.903912227, 3.1892472e-03, -2.4001475e-04, 1.1192829e-05, 1.499604e-06, 1.0928062e-07, -2.0792985e-08, -9.5516315e-10, 3.9620399e-10, -3.9449301e-11),
    9: (-1.0, 5.991963e-03, 2.2543612e-04, 2.9253843e-06, 3.0057103e-07, -2.6859917e-08, -8.535549e-09, 3.7621402e-10, -6.6118151e-11, -3.7319154e-12),
    10: (0.0, 2.2021407e-03, 2.642113e-04, -1.4711465e-05, -4.6989346e-07, -2.5092125e-08, 8.2799824e-10, -7.1905854e-11, 6.8388529e-11, -1.6432139e-12),
    11: (-1.19765591, -3.5815697e-04, -2.8087034e-05, -1.9644925e-06, -3.3923381e-08, -1.7701009e-09, -9.2765556e-10, -4.3637444e-11, -2.073993e-12, 1.1348684e-12),
    14: (-3.8533121, -5.180169e-03, 2.4709447e-06, 8.6041312e-07, -5.052154e-07, 6.2242325e-08, 2.1116828e-08, -3.0768516e-09, 1.3664841e-10, 5.0298887e-13),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
