"""US7110188B2/embodiment-5: camera lens, 5 elements, 6.3 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.3 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.589, 1.0, (1.525, 56)),  # 1
    (-3.717, 0.2, None),
    (0.0, 0.3, None),  # 3: stop
    (3.807, 2.82, (1.7725, 49.6)),
    (-3.247, 0.5, (1.80518, 25.4)),  # 5
    (-108.582, 1.78, None),
    (-1.383, 0.8, (1.525, 56)),
    (-1.527, 0.28, None),
    (-17.905, 1.14, (1.525, 56)),
    (-191.94, 0.5, None),  # 10
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.2, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.535706, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.78123, 1.53449e-03, 1.02054e-04, -1.22333e-06, 0.0, 0.0),
    2: (0.015488, 8.41192e-03, -5.80279e-05, 2.79449e-05, 0.0, 0.0),
    7: (-1.44086, -5.28384e-02, 9.44615e-03, 1.93019e-03, -4.16332e-04, 0.0),
    8: (-0.916098, -9.38012e-04, 2.19031e-03, 1.06223e-03, -8.94564e-05, 0.0),
    9: (0.381666, -3.43659e-03, -6.72019e-05, -5.99934e-05, -7.68731e-06, 2.1546e-06),
    10: (0.01, -1.24178e-02, 7.5502e-04, -8.1415e-05, 1.8005e-06, 8.6085e-10),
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
