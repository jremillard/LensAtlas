"""US10101565B2/example-3: camera lens, 7 elements, 19.146 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 19.146 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.17427, 0.46, (1.5927, 35.31)),  # 1
    (6.80509, 2.219, (1.883, 40.76)),
    (32.7984, 1.188, None),
    (0.0, 1.425, None),  # 4: stop
    (-19.11103, 0.555, (1.69895, 30.13)),  # 5
    (8.50562, 3.15, (1.883, 40.76)),
    (-17.3692, 1.15, None),
    (-6.54879, 1.542, (1.56867, 58.5)),
    (-9.44298, 4.497, None),
    (80.82271, 1.5, (1.68201, 31.43)),  # 10
    (34.16046, 0.281, None),
    (32.80578, 4.32, (1.883, 40.76)),
    (77.88003, 3.0, None),
    (0.0, 1.3, (1.49784, 54.98)),
    (0.0, 1.159, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (-1.0, 1.3782299e-03, -3.6997291e-03, 3.3681619e-03, -7.5986859e-04, -5.3532224e-04, 4.3160944e-04, -1.0650521e-04, -2.6087214e-05, 3.1009563e-05, -7.7830763e-06, -1.7600284e-06, 1.2281032e-06, -9.1421069e-08, -6.0783155e-08, 1.2422757e-08, 5.0752964e-10, -3.2668466e-10, 2.3708789e-11),
    9: (-1.0, 1.6676754e-03, -1.8335552e-03, 1.174885e-03, -1.2035532e-05, -1.8794551e-04, 5.178932e-05, 7.2448503e-06, -5.7510225e-06, 6.1824664e-07, 2.443337e-07, -7.3809381e-08, -1.4270243e-09, 2.9376492e-09, -1.9038881e-10, -5.5421623e-11, 5.8875105e-12, 3.962256e-13, -5.2236758e-14),
    10: (-1.0, 7.1558711e-03, -4.8021486e-03, 7.1422544e-04, 1.6874481e-04, -6.9018764e-05, 8.1274057e-07, 2.4123158e-06, -1.9081862e-07, -4.5534305e-08, 5.3486267e-09, 5.5415356e-10, -8.1215531e-11, -4.5610356e-12, 7.6746496e-13, 2.2461072e-14, -4.1642606e-15, -4.9134821e-17, 9.82285e-18),
    11: (-1.0, 5.5995896e-03, -2.8094446e-03, 1.4207462e-04, 1.3115271e-04, -2.6803727e-05, -1.3953091e-06, 8.5543702e-07, -3.0913949e-08, -1.2229615e-08, 9.4454276e-10, 8.3877411e-11, -9.9256894e-12, -1.6272599e-13, 4.397461e-14, -6.9589357e-16, -6.3239958e-17, 3.2487669e-18, -8.5354671e-20),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
