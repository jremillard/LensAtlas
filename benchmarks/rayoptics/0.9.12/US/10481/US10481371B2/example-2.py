"""US10481371B2/example-2: wide-angle lens, 13 elements, 23.67 mm, f/4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 23.67 / 4.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.7788, 1.6995, (1.6393, 44.87)),  # 1
    (15.7772, 7.9589, None),
    (77.2816, 2.113, (1.58313, 59.38)),
    (16.7128, 10.9507, None),
    (-148.5984, 1.784, (1.497, 81.54)),  # 5
    (36.8189, 0.2002, None),
    (31.763, 13.0564, (1.673, 38.15)),
    (-15.3482, 3.2621, (1.92286, 18.9)),
    (-46.8856, 0.2068, None),
    (-59.0536, 3.2736, (1.95906, 17.47)),  # 10
    (-26.8523, 10.2233, None),
    (0.0, 5.7998, None),  # 12: stop
    (44.6276, 1.2004, (1.95375, 32.32)),
    (27.946, 0.1203, None),
    (25.0248, 9.3824, (1.43875, 94.66)),  # 15
    (-14.5715, 1.25, (1.91082, 35.25)),
    (-20.3581, 2.9216, None),
    (-7349.6985, 3.7895, (1.80625, 40.91)),
    (-33.9716, 0.1998, None),
    (-130.4865, 1.2501, (1.60342, 38.03)),  # 20
    (26.6684, 6.7692, None),
    (-38.9889, 1.3995, (1.90043, 37.37)),
    (-146.2521, 1.7893, None),
    (75.5306, 9.4255, (1.53775, 74.7)),
    (-54.3543, 19.9225, None),  # 25
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.016463, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-5.965975, 4.6653302e-07, 3.4117971e-04, -1.8283852e-05, -2.3740586e-06, 2.8989142e-07, -1.0548746e-08, 1.0688172e-09, -1.5005147e-10, 2.7243231e-12, 6.7080052e-13, -2.7983389e-14, -1.7193877e-15, 1.4018026e-16, -2.6735381e-18),
    4: (-2.6369191, -1.7209328e-05, 4.4767525e-04, -2.7257913e-05, 1.3451971e-05, -7.5986519e-06, 1.8973006e-06, -2.4434696e-07, 1.3996695e-08, 1.4649409e-10, -4.0730522e-11, -2.974332e-12, 5.6809886e-13, -2.8331206e-14, 4.9262523e-16),
    18: (-3.9629185, 3.4323663e-05, -1.3890062e-04, 8.0772735e-05, -2.7613794e-05, 5.1606201e-06, -5.0511346e-07, 1.5377057e-08, 1.1808377e-09, -1.0190951e-11, -1.688424e-11, 1.2563734e-12, -8.7637352e-15, -2.0474736e-15, 5.8768567e-17),
    19: (-0.88810717, 3.2308856e-05, -1.2217347e-04, 7.916274e-05, -2.6073453e-05, 4.5643804e-06, -3.8927651e-07, 5.488391e-09, 9.5204657e-10, 1.08598e-10, -2.4989432e-11, 1.2071395e-12, 2.2413646e-14, -3.4848505e-15, 8.0032862e-17),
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
