"""US12613397B2/example-7: camera lens, 13 elements, 56.68 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 56.68 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-74.2002, 1.5004, (1.62589, 35.71)),  # 1
    (54.7951, 4.5676, None),
    (67.2973, 10.3301, (1.8485, 43.79)),
    (-91.8786, 10.5, None),
    (36.0389, 6.9203, (1.497, 81.54)),  # 5
    (-673.5026, 0.6005, None),
    (195.91, 1.2104, (1.7888, 28.43)),
    (29.3996, 3.0504, (1.95906, 17.47)),
    (46.3189, 4.3619, None),
    (0.0, 7.2745, None),  # 10: stop
    (-22.9652, 1.5064, (1.77288, 49.52)),
    (-23.073, 0.4999, None),
    (-34.3566, 1.2696, (1.60342, 38.01)),
    (34.2968, 7.8557, (1.883, 39.22)),
    (-38.9773, 0.5, None),  # 15
    (-44.0475, 1.2501, (1.62589, 35.71)),
    (30.0091, 9.1601, (1.497, 81.54)),
    (-31.2278, 1.8, None),
    (89.0283, 6.0002, (2.0509, 26.94)),
    (-60.9661, 1.5201, (1.7888, 28.43)),  # 20
    (42.6519, 8.3048, None),
    (-362.5889, 5.8667, (1.68948, 31.02)),
    (-49603.468, 18.5774, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 1.1168, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, 2.5834482e-05, 1.4230447e-07, 1.0863765e-09, -7.1869644e-12, -1.8017228e-14, 1.9336504e-16, 2.104118e-19, -4.799519e-21, 1.0653244e-23),
    12: (0.0, 3.5233375e-05, 1.2017891e-07, 1.3469675e-09, -9.4293828e-12, 4.3520165e-15, 1.2332495e-16, -1.1370078e-20, -3.0882641e-21, 7.9618424e-24),
    22: (0.0, -1.9489798e-05, 4.5980287e-09, -1.3030472e-10, 4.6758898e-13, -9.1351399e-16, -1.0803165e-18, 3.728667e-21, 2.3552136e-24, -1.6142404e-26),
    23: (0.0, -1.8756029e-05, -1.4958224e-09, -1.1231071e-11, -1.9986449e-14, 8.1504928e-17, -1.41991e-19, -6.3534328e-22, 1.9831483e-24, -1.964518e-27),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
