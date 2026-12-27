"""US9778446B2/example-1: wide-angle lens, 9 elements, 3.67 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.6815, 0.7, (1.729157, 54.68)),  # 1
    (5.8808, 2.8, None),
    (35.7143, 0.3, (1.882023, 37.22)),
    (6.9411, 1.2, None),
    (10.0, 1.7, (1.95906, 17.47)),  # 5
    (22.0922, 13.762, None),
    (0.0, 0.4, None),  # 7: stop
    (6.4426, 2.0, (1.6935, 53.2)),
    (62.1837, 0.1, None),
    (14.0536, 1.61, (1.592824, 68.63)),  # 10
    (-24.3953, 0.4, (1.688931, 31.07)),
    (6.2482, 0.6, None),
    (5.5555, 1.7, (1.497103, 81.56)),
    (-11.2487, 1.014, None),
    (-1230.1702, 0.9, (1.820798, 42.71)),  # 15
    (10.0, 3.025, None),
    (-250.0225, 2.0, (1.772499, 49.6)),
    (-13.6843, 2.595, None),
    (0.0, 0.8, (1.516798, 64.2)),
    (0.0, 0.500976, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 1.2471921e-03, 8.2377649e-04, -2.9253968e-05, -7.3766154e-05, 1.6367046e-05, -1.5745968e-06, 1.0493931e-07, -2.4865e-08, 6.1694579e-09, -5.0572454e-10),
    4: (0.0, 1.217094e-03, 6.9454669e-04, -1.1498703e-04, -2.2351372e-05, -2.5134499e-06, 6.086057e-07, 1.5819689e-07, -1.1672548e-07, 2.8380961e-08, -2.4196924e-09),
    8: (0.0, 0.0, -1.111643e-04, 0.0, -3.5641574e-06, 0.0, -2.1998583e-06, 0.0, 4.0840696e-07, 0.0, -2.4053563e-08),
    13: (0.0, 0.0, -1.3595713e-03, 0.0, -4.4907634e-05, 0.0, 6.0641999e-06, 0.0, -1.4160486e-06, 0.0, 8.8304837e-08),
    16: (0.0, 0.0, 1.2919375e-03, 0.0, -3.7999191e-05, 0.0, 1.5261989e-05, 0.0, -2.9221059e-06, 0.0, 1.7878791e-07),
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
