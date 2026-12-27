"""US9933598B2/example-1: wide-angle lens, 6 elements, 3.15 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.15 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.4989, 1.02, (1.58913, 61.13)),  # 1
    (3.8397, 2.183, None),
    (-6.6801, 0.7505, (1.53112, 55.3)),
    (-403.5513, 0.9137, None),
    (-32.8213, 2.8524, (1.6968, 55.53)),  # 5
    (-6.0304, 1.4, None),
    (0.0, 2.6141, None),  # 7: stop
    (10.8703, 1.2, (1.53112, 55.3)),
    (-4.3607, 0.2, None),
    (37.3079, 2.2435, (1.6779, 55.34)),  # 10
    (-3.7589, 0.135, None),
    (-3.1729, 1.0, (1.63367, 23.82)),
    (25.0019, 3.6983, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (1.6333077, -1.3752455e-18, 2.0651146e-02, -3.9873133e-03, -8.0026612e-05, -7.8498773e-05, 3.1982832e-05, 1.9813944e-05, -5.9470159e-06, -9.3369882e-07, 3.5036862e-07, 2.105403e-08, -9.9928964e-09, -1.6341649e-10, 1.1610788e-10),
    4: (-4.1281526, -2.9226644e-17, 1.431552e-02, 1.0045646e-02, -7.5491506e-03, 8.9684228e-04, 5.812462e-04, -5.182196e-05, -5.8402135e-05, -7.168465e-08, 5.4423458e-06, -2.6591387e-07, -2.749145e-07, 8.9496614e-09, 8.0782936e-09),
    8: (2.6619142, -5.4300948e-18, -4.7573916e-03, 1.0781272e-02, -4.1072455e-03, -8.1620684e-03, 7.1462927e-03, 7.350448e-04, -2.1463516e-03, 1.7379031e-04, 3.0321887e-04, -4.2999248e-05, -1.9105442e-05, 2.8867004e-06, 1.7154804e-07),
    9: (0.1502689, -3.6087793e-18, 7.364474e-03, -3.4229822e-03, 8.819579e-04, 6.5515226e-04, -2.6021296e-04, -1.7200715e-05, 2.0104655e-05, -9.4543994e-07, -1.2042158e-07, -3.8539461e-08, -6.3919014e-08, 4.2315332e-09, 2.4376563e-09),
    12: (-0.61148668, -5.6662176e-19, -4.4634429e-05, 2.8625802e-03, -1.1365009e-03, -7.1702264e-04, 3.8700337e-04, 8.8942297e-05, -6.8159137e-05, -5.0995989e-06, 5.5486622e-06, 1.2880219e-07, -1.9460092e-07, 5.194663e-12, 2.3273169e-09),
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
