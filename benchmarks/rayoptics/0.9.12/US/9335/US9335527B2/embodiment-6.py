"""US9335527B2/embodiment-6: camera lens, 9 elements, 4.84 mm, f/3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.84 / 3.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.7182, 0.5, (1.92286, 20.88)),  # 1: stop
    (13.7768, 2.3651, (1.61738, 63.71)),
    (-91.2728, 0.538, None),
    (-44.2167, 0.4, (1.8061, 40.73)),
    (5.9914, 1.9629, None),  # 5
    (-310.7674, 0.5833, (1.5147, 63.78)),
    (8.2957, 0.1, None),
    (7.9309, 1.2708, (2.1042, 17.02)),
    (13.193, 11.747, None),
    (4.3999, 1.4401, (1.589, 61.05)),  # 10
    (-13.5025, 0.1, None),
    (5.1433, 0.8903, (1.6258, 35.74)),
    (23.0818, 0.35, (1.805, 25.45)),
    (3.1431, 4.42, None),
    (32.3776, 1.6137, (1.5312, 56.51)),  # 15
    (-13.7628, 3.781, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.385, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.521287e-05, 1.373912e-08, -4.253255e-10, 0.0),
    6: (10.0, -2.336259e-03, 1.298976e-04, -2.775527e-06, 4.342168e-08),
    7: (0.436746, -2.600253e-03, 1.584745e-04, -3.89571e-06, 6.347384e-08),
    10: (-0.608667, -3.443648e-04, -1.122422e-05, 1.326415e-05, -1.285796e-06),
    11: (-9.947756, 2.571124e-04, 8.147455e-06, 1.094288e-05, -1.03113e-06),
    15: (-0.871209, 1.31353e-03, -1.385977e-04, 8.107026e-06, -1.688482e-07),
    16: (-2.34278, 1.948952e-03, -2.103154e-04, 1.134154e-05, -2.256293e-07),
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
