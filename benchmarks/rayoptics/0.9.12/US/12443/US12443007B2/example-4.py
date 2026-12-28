"""US12443007B2/example-4: wide-angle lens, 11 elements, 10.341 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 10.341 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.28354, 1.0, (1.883, 39.22)),  # 1
    (13.15783, 2.0, None),
    (27.88073, 2.0, (1.58313, 59.38)),
    (9.9247, 4.659, None),
    (23.25815, 1.442, (1.51633, 64.14)),  # 5
    (9.95333, 5.716, None),
    (-14.8134, 2.0, (1.68948, 31.02)),
    (-13.67934, 1.5, None),
    (29.6186, 6.74, (1.51742, 52.43)),
    (13.32631, 3.711, (1.48749, 70.44)),  # 10
    (-15.14585, 0.75, None),
    (0.0, 11.266, None),  # 12: stop
    (25.8188, 1.0, (1.883, 39.22)),
    (10.22578, 2.373, (1.71736, 29.52)),
    (23.26511, 0.114, None),  # 15
    (15.84898, 2.978, (1.4971, 81.56)),
    (-58.59912, 0.721, None),
    (24.75085, 1.0, (1.963, 24.11)),
    (10.14308, 4.134, (1.52841, 76.45)),
    (-221.81751, 12.647, None),  # 20
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 2.385, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 2.6851326e-04, -1.1135318e-05, -1.3372071e-06, 8.6387783e-08, 7.605668e-09, -1.150565e-10, -4.6841411e-11, 2.5090626e-13, 1.0814883e-13),
    4: (0.0, 2.6098418e-04, 1.3361855e-06, -3.2692693e-06, 2.9150149e-07, -1.2134103e-08, 1.352125e-09, 1.4021694e-10, -1.4283715e-11, -3.6594459e-13),
    7: (0.0, -1.1325298e-04, 0.0, 8.1244265e-07, 0.0, -8.4292067e-09, 0.0, 3.0624136e-11, 0.0, 0.0),
    8: (0.0, -5.878548e-05, 0.0, 6.3708659e-07, 0.0, -6.2880744e-09, 0.0, 2.694782e-11, 0.0, 0.0),
    16: (0.0, 2.0520359e-05, 0.0, 1.5370532e-07, 0.0, 1.2939493e-09, 0.0, -4.767335e-11, 0.0, 0.0),
    17: (0.0, 5.4596044e-05, 0.0, -1.8025519e-08, 0.0, 3.4813048e-09, 0.0, -8.4368736e-11, 0.0, 0.0),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
