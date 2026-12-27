"""US12596238B2/example-13: camera lens, 14 elements, 3.19 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 3.19 / 1.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.1601, 3.6237, (1.94732, 6.95)),  # 1
    (31.3101, 9.3877, None),
    (31.8121, 11.9137, (2.27234, 5.63)),
    (13.0376, 7.356, None),
    (-3007.5741, 4.3374, (1.94732, 6.95)),  # 5
    (16.3596, 2.8213, None),
    (34.642, 1.7754, (1.94732, 6.95)),
    (20.2174, 4.5996, None),
    (-12.6405, 2.3914, (1.43023, 22.04)),
    (111.9482, 7.7694, (1.86146, 5.84)),  # 10
    (-21.2531, 3.8278, None),
    (31.7882, 17.76, (1.42625, 24.99)),
    (-28.4769, 9.9287, None),
    (0.0, 1.2028, None),  # 14: stop
    (-11.5002, 0.8897, (1.43023, 22.04)),  # 15
    (-10.9353, 0.6096, None),
    (13.8387, 4.7663, (1.42625, 24.99)),
    (-9.7038, 0.8066, (1.80944, 6.9)),
    (-481.6093, 0.2629, None),
    (52.9812, 3.1979, (1.43023, 22.04)),  # 20
    (-13.4856, 0.4395, None),
    (-51.9591, 0.7148, (1.78784, 12.21)),
    (42.8393, 1.4955, (1.64722, 12.33)),
    (143.4306, 0.3581, None),
    (23.5249, 5.1654, (1.4861, 19.45)),  # 25
    (-14.3922, 1.0, None),
    (0.0, 1.0, (1.5005, 13.45)),
    (0.0, 7.8688, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    5: (-28755175.0, -1.3174583e-19, 3.0521992e-05, 7.2636088e-06, -1.6414799e-07, -8.9611934e-08, 2.8927067e-09, 5.6459406e-10, -4.794757e-11, -2.0865694e-12, 3.2593679e-13, 5.0546941e-15, -1.1482059e-15, -7.6914506e-18, 2.2030977e-18, 6.7595581e-21, -2.2003089e-21, -2.6172046e-24, 8.9943387e-25),
    6: (0.0330633, -3.7546441e-20, -4.8895745e-05, 6.2706647e-05, -9.906418e-08, -2.0035481e-06, 9.7755213e-08, 3.584747e-08, -1.8995008e-09, -4.0513867e-10, 1.2411651e-11, 2.8977143e-12, 2.5211691e-15, -1.2590975e-14, -4.0006426e-16, 3.0140742e-17, 1.7554217e-18, -3.033596e-20, -2.413652e-21),
    25: (1.9707887, -8.0951286e-20, -5.9480611e-05, -2.7709189e-05, -1.8074862e-05, 1.4136715e-06, 2.7679401e-06, -4.0029155e-08, -2.2457908e-07, 5.4403279e-11, 1.0456962e-08, 4.4811664e-11, -2.9276687e-10, -1.6130323e-12, 4.8877089e-12, 2.4238208e-14, -4.4922824e-14, -1.3883374e-16, 1.7530244e-16),
    26: (-2.1101276, 0.0, -3.5315165e-05, 6.3787462e-06, -1.7818839e-05, 1.0884153e-06, 1.2682153e-06, -1.128613e-07, -3.3722703e-08, 6.0149791e-09, -5.1649292e-10, -1.9159948e-10, 5.7561342e-11, 3.6326485e-12, -1.5333236e-12, -3.7656809e-14, 1.8515373e-14, 1.6370608e-16, -8.7365996e-17),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
