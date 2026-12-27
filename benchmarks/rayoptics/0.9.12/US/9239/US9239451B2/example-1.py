"""US9239451B2/example-1: camera lens, 30 elements, 8.49 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 8.49 / 1.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1323.0184, 4.4, (1.8044, 39.59)),  # 1
    (279.0618, 1.8, None),
    (275.4849, 26.5, (1.43387, 95.2)),
    (-950.6756, 27.64, None),
    (421.5836, 22.07, (1.43387, 95.2)),  # 5
    (-641.906, 0.1, None),
    (188.5475, 19.68, (1.43387, 95.2)),
    (531.7638, 0.99, None),
    (210.3404, 10.89, (1.43875, 94.93)),
    (358.5769, 1.76, None),  # 10
    (-28450.8536, 1.8, (1.90366, 31.32)),
    (840.3386, 1.42, None),
    (-244.2424, 1.8, (2.001, 29.13)),
    (60.9567, 5.35, None),
    (-133.0211, 1.75, (1.816, 46.62)),  # 15
    (116.8464, 7.83, (1.80809, 22.76)),
    (-51.1801, 0.61, None),
    (-50.3612, 4.48, (1.95906, 17.47)),
    (-31.7174, 4.04, (1.883, 40.76)),
    (68.0524, 5.41, None),  # 20
    (186.3343, 4.6, (1.43875, 94.93)),
    (-191.0643, 286.13, None),
    (-337.761, 5.9, (1.497, 81.54)),
    (-114.6061, 1.59, None),
    (151.7214, 2.0, (1.92286, 18.9)),  # 25
    (146.8493, 13.9, (1.497, 81.54)),
    (-146.4123, 0.1, None),
    (-4335.0582, 6.72, (1.618, 63.33)),
    (-157.8726, 2.0, (1.92286, 18.9)),
    (-409.2567, 0.1, None),  # 30
    (116.4725, 11.63, (1.43875, 94.93)),
    (-231.7457, 0.94, None),
    (0.0, 5.57, None),  # 33: stop
    (-86.4324, 1.8, (1.883, 40.76)),
    (124.2381, 0.01, None),  # 35
    (40.187, 1.8, (2.00069, 25.46)),
    (44.5253, 14.93, None),
    (688.1614, 1.8, (1.804, 46.58)),
    (58.4126, 11.53, (1.80518, 25.43)),
    (-34.535, 1.8, (1.90366, 31.32)),  # 40
    (-121.7822, 10.62, None),
    (-49.6566, 1.8, (1.497, 81.54)),
    (-99.0023, 10.78, None),
    (-709.1882, 1.8, (1.90366, 31.32)),
    (58.1921, 0.01, None),  # 45
    (55.3165, 8.91, (1.48749, 70.23)),
    (-50.6334, 6.1, None),
    (88.3141, 7.68, (1.497, 81.54)),
    (-44.7262, 1.8, (1.72, 43.69)),
    (-63.7882, 5.78, None),  # 50
    (78.8629, 1.8, (1.83481, 42.71)),
    (25.9619, 7.31, (1.51823, 58.9)),
    (-231.0654, 0.0, None),
    (0.0, 33.0, (1.60863, 46.6)),
    (0.0, 13.2, (1.51633, 64.14)),  # 55
    (0.0, 17.83, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (-91939464.0, -1.6512106e-05, 7.325109e-06, -1.7438475e-06, 2.2957313e-07, -1.7383202e-08, 7.5934372e-10, -1.7705144e-11, 1.7004571e-13),
    21: (29.956023, 2.0397629e-05, -4.2510888e-06, 1.1877326e-06, -1.1874151e-07, 6.706972e-09, -2.1276615e-10, 3.3430959e-12, -1.8746671e-14),
    32: (-12.535295, 8.2626571e-07, 2.4574277e-08, 1.8451905e-08, -1.3663881e-09, 5.8771894e-11, -1.437929e-12, 1.8464382e-14, -9.6147296e-17),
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
