"""US10126534B2/example-1: wide-angle lens, 10 elements, 2.43 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.43 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.31915, 1.014, (1.8, 29.84)),  # 1
    (3.43524, 1.021, None),
    (25.24978, 0.563, (1.53112, 55.3)),
    (3.82209, 2.704, None),
    (-10.25368, 1.012, (1.59282, 68.62)),  # 5
    (4.58845, 0.21, None),
    (5.36646, 2.254, (1.883, 40.76)),
    (-8.53492, 2.27, None),
    (0.0, 0.225, None),  # 9: stop
    (10.97865, 0.916, (1.53112, 55.3)),  # 10
    (-5.47894, 0.225, None),
    (-8.03099, 0.563, (1.7859, 44.2)),
    (3.84304, 2.126, (1.497, 81.54)),
    (-4.84976, 0.225, None),
    (6.43949, 2.065, (1.53112, 55.3)),  # 15
    (-3.92986, 0.225, None),
    (-5.32161, 0.563, (1.8, 29.84)),
    (5.28788, 2.451, (1.497, 81.54)),
    (-5.60671, 3.023, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, -7.0382068e-18, 6.1765716e-02, -2.0476378e-02, -3.6519374e-03, 3.1888905e-03, 3.281921e-05, -2.9161972e-04, 1.7530083e-05, 1.4865165e-05, -2.2030589e-06),
    4: (-5.3860663, 1.2512899e-03, 7.0338531e-02, -3.0487073e-03, -1.7029685e-02, 4.3068658e-03, 2.987134e-03, -1.4216292e-03, -8.7630654e-05, 1.1415871e-04, -1.3417545e-05),
    10: (0.0, -3.5177231e-17, -8.3851595e-03, -5.0920775e-03, 4.3764741e-03, -5.0265478e-03, 1.2901144e-03, 1.7460366e-03, -2.5098175e-03, 1.3113798e-03, -3.1087869e-04),
    11: (0.0, -2.7632266e-17, -1.0809975e-02, 1.5256061e-03, -5.2126009e-03, 1.3276128e-03, 4.3651101e-03, -5.5600472e-03, 2.1673942e-03, -5.7076089e-05, -1.2088863e-04),
    15: (0.0, 0.0, -4.192797e-03, 1.5708422e-03, 2.5589142e-04, -1.9833597e-03, 1.4164491e-03, -2.2630085e-04, -1.5924379e-04, 7.6343519e-05, -9.76918e-06),
    16: (0.0, 1.7062371e-17, 2.3965961e-03, -2.0383009e-03, 5.3798824e-03, -5.3673251e-03, 1.8444177e-03, 4.2530995e-04, -5.3836422e-04, 1.5923857e-04, -1.6377765e-05),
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
