"""US10018811B2/example-1: camera lens, 13 elements, 16.48 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 16.48 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.3268, 2.2, (1.84666, 23.78)),  # 1
    (18.2985, 6.4628, None),
    (101.4033, 1.8, (1.58313, 59.37)),
    (24.8055, 8.1652, None),
    (-54.0691, 1.2, (1.48749, 70.24)),  # 5
    (48.5554, 0.7482, None),
    (70.2046, 5.44, (2.001, 29.13)),
    (-47.635, 1.38, (1.51742, 52.43)),
    (269.0688, 0.1436, None),
    (28.1259, 5.35, (1.883, 40.76)),  # 10
    (424.0469, 5.5671, None),
    (23.0504, 3.32, (1.816, 46.62)),
    (273.0245, 0.13, None),
    (49.5397, 1.0, (1.92286, 18.9)),
    (16.394, 4.3829, None),  # 15
    (0.0, 3.8277, None),  # 16: stop
    (-11.7384, 1.87, (1.80348, 40.45)),
    (-13.2023, 1.1383, None),
    (-29.6767, 4.52, (1.59282, 68.62)),
    (-11.127, 1.3, (1.64769, 33.79)),  # 20
    (-15.9271, 0.13, None),
    (0.0, 6.01, (1.497, 81.61)),
    (-17.3654, 1.0017, None),
    (125.9601, 2.8, (1.94595, 17.98)),
    (52.8849, 13.7445, None),  # 25
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 2.1206, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (2.0752596, -2.6531748e-04, 1.1298117e-04, 4.1026774e-05, -9.4555654e-06, 6.1495285e-07, -9.2607734e-10, -3.2078817e-10, -1.0029111e-10, 1.0774764e-12, 3.3183604e-13, 1.9993012e-14, -1.5700008e-15, -8.1219883e-17, 2.0351729e-18, 3.8188631e-19, -1.1250958e-20, -3.0246245e-22, 1.0493545e-23),
    4: (-0.00423896, -3.4957907e-04, 1.1431746e-04, 5.6230975e-05, -1.3625626e-05, 1.0481089e-06, -1.4116031e-08, -8.7386914e-10, -1.1803106e-10, 5.4917878e-12, 4.566613e-13, 1.2608406e-14, -2.8484882e-15, -7.2513713e-17, 5.6553464e-18, 5.326996e-19, -2.4152388e-20, -4.4861106e-22, 2.2384282e-23),
    17: (-0.51438177, -1.3557524e-05, 4.0045257e-06, -2.7170685e-05, 8.9246958e-06, -4.6664264e-07, -1.4315616e-07, 9.7408852e-09, 7.5130458e-09, -2.0995964e-10, -3.4306612e-10, 4.1858436e-11, -7.3662898e-13, 1.9227467e-13, -3.9619707e-14, -1.69503e-15, 6.0255568e-16, -3.2537737e-17, 4.4063532e-19),
    18: (-0.21846116, 7.0877725e-05, 4.3287259e-05, 2.1066997e-05, -5.3988528e-06, 6.4638873e-07, 1.3600375e-07, -7.8107596e-09, -5.0942183e-09, 6.9123977e-11, 1.932942e-10, -2.0721434e-11, 1.3892855e-13, -9.558983e-14, 2.0599768e-14, 1.0951853e-15, -3.1633447e-16, 1.3778648e-17, -4.4916662e-20),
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
