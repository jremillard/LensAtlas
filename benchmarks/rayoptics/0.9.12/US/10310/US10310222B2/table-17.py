"""US10310222B2/table-17: miniature camera lens, 6 elements, 3.4 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.4 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.15, None),  # 1
    (0.0, -0.15, None),  # 2: stop
    (2.1748, 0.445, (1.545, 56)),
    (5.78, 0.3013, None),
    (3.8696, 0.254, (1.64, 23.5)),  # 5
    (1.9881, 0.1001, None),
    (3.6739, 0.5747, (1.545, 56)),
    (-29.8327, 0.31, None),
    (-5.1126, 0.4803, (1.545, 56)),
    (14.6872, 0.1, None),  # 10
    (1.2741, 0.45, (1.545, 56)),
    (4.3153, 0.2492, None),
    (1.35, 0.4736, (1.545, 56)),
    (0.9443, 0.4246, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.6, None),
    (0.0, 0.000826, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, -3.17114e-03, 1.27088e-02, -1.29786e-02, 1.57762e-03, -1.35311e-03, 1.60702e-03, 0.0, 0.0, 0.0),
    4: (0.0, -4.4499e-02, 3.42718e-02, -5.32181e-02, 4.08889e-02, -4.42642e-02, 2.03239e-02, 0.0, 0.0, 0.0),
    5: (0.0, -2.27544e-01, 1.02731e-01, -1.15209e-02, -8.80825e-02, 4.84886e-02, -3.30751e-03, 0.0, 0.0, 0.0),
    6: (0.0, -2.21474e-01, 1.2495e-01, -1.56472e-02, -6.98633e-02, 5.08563e-02, -1.12968e-02, 0.0, 0.0, 0.0),
    7: (0.0, -1.43567e-02, -3.47267e-02, 5.54434e-02, -5.22529e-02, 1.81502e-02, -2.2103e-03, 0.0, 0.0, 0.0),
    8: (0.0, 1.5108e-02, -2.45473e-02, 1.53177e-03, 3.65131e-03, -1.23565e-02, 4.35622e-03, 0.0, 0.0, 0.0),
    9: (0.0, -1.69569e-02, 4.62799e-02, -2.02428e-02, -7.52965e-02, 1.5075e-01, -1.1988e-01, 4.35945e-02, -5.95775e-03, 0.0),
    10: (0.0, -5.3974e-01, 6.22267e-01, -5.18306e-01, 2.74857e-01, -6.61238e-02, -3.71488e-03, 4.94593e-03, -6.70823e-04, 0.0),
    11: (-1.0, -2.14945e-01, 2.56593e-01, -3.0897e-01, 2.03488e-01, -7.83501e-02, 1.72419e-02, -1.97129e-03, 8.98207e-05, 0.0),
    12: (0.0, 2.97719e-01, -3.19603e-01, 1.43355e-01, -2.97407e-02, -9.19077e-04, 1.78255e-03, -3.27004e-04, 1.94546e-05, 1.19759e-08),
    13: (-1.0, -2.83537e-01, 5.92051e-02, 3.30343e-02, -2.95176e-02, 1.07906e-02, -2.25606e-03, 2.7817e-04, -1.88103e-05, 5.36844e-07),
    14: (-1.0, -3.75554e-01, 1.96637e-01, -8.15183e-02, 2.44442e-02, -4.85618e-03, 6.00085e-04, -4.2914e-05, 1.5499e-06, -1.98194e-08),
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
