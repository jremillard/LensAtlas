"""US7995293B2/example-6: camera lens, 4 elements, 2.64 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.64 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.915, 0.35, (1.514, 56.5)),  # 1
    (0.0, 0.3, (1.52, 62)),  # 2: stop
    (0.0, 0.17, (1.514, 56.5)),
    (3.087, 0.31, None),
    (-6.096, 0.2, (1.571, 34.9)),  # 5
    (0.0, 1.1, (1.52, 62)),
    (0.0, 0.3, (1.571, 34.9)),
    (5.576, 0.09, None),
    (0.0, 0.5, (1.507, 63.4)),
    (0.0, -0.03093, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.6456, -1.522e-01, 4.2703e+00, -3.4077e+01, 1.5134e+02, -3.4871e+02, 3.2787e+02),
    4: (-5.919, 3.9272e-01, -5.4657e+00, 4.6511e+01, -1.4653e+02, 1.926e+01, 5.1393e+02),
    5: (28.141, -6.9873e-01, 4.7225e+00, -4.0103e+01, 1.76433e+02, -4.1065e+02, 3.7195e+02),
    8: (-30.0, -4.1539e-03, -3.4432e-03, -4.9522e-02, 2.6827e-02, -4.4354e-03, 0.0),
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
print(json.dumps(out))
