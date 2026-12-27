"""US10698182B2/example-3: camera lens, 10 elements, 18.588 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 18.588 / 2.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.50342, 1.0, (1.51299, 65.69)),  # 1
    (11.49413, 5.941, None),
    (99.991, 2.7, (1.5168, 64.2)),
    (-1389.25233, 3.5, None),
    (-74.06658, 1.51, (1.64769, 33.79)),  # 5
    (14.67807, 4.277, (1.883, 39.22)),
    (-35.13863, 4.87, None),
    (0.0, 3.0, None),  # 8: stop
    (-22.12474, 2.2, (1.9027, 31)),
    (-55.55281, 0.258, None),  # 10
    (0.0, 4.948, (1.6968, 55.53)),
    (-11.26472, 0.82, (1.58144, 40.75)),
    (32.84965, 5.04, (1.7725, 49.6)),
    (-15.85999, 4.147, None),
    (-100.00001, 0.54, (1.74, 28.3)),  # 15
    (33.22344, 5.0, None),
    (52.72759, 2.1, (1.618, 63.33)),
    (0.0, 11.02, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.002, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 7.7300378e-04, -7.229509e-04, 4.7902748e-04, -2.3512334e-04, 8.5796401e-05, -2.1703166e-05, 3.4588742e-06, -2.9517025e-07, 8.2418753e-09, -4.7675643e-10, 2.5014909e-10, -2.503471e-11, -3.0010624e-13, 1.6921631e-13, -8.4889752e-15, 1.0993931e-16, 0.0, 0.0),
    4: (0.0, -1.8359454e-05, 4.8038339e-05, 5.9677393e-06, -8.4202945e-06, 2.4065237e-06, -3.6827828e-07, 4.5209022e-08, -4.2040518e-09, 8.3677679e-11, -3.7883575e-11, 9.0332641e-12, 9.4318896e-13, -2.3456068e-13, 2.9627946e-15, 5.0721896e-17, 1.6446245e-16, -1.0336468e-17, 0.0),
    9: (0.0, 2.5097885e-05, 2.570199e-04, -8.6417181e-05, 3.8565573e-05, -3.2098647e-06, -2.8911666e-06, 6.5107628e-07, 1.0886069e-07, -4.7619602e-08, -7.5044432e-10, 1.9037019e-09, -9.5259692e-11, -4.0330521e-11, 2.3665181e-12, 4.7236667e-13, 4.673668e-14, -1.9598345e-14, 1.1750661e-15),
    10: (0.0, 3.5069803e-04, 6.658355e-05, 5.8705351e-06, 3.8295096e-05, -1.0196699e-05, -2.5991662e-06, 1.2402944e-06, 5.542416e-08, -7.6211985e-08, 2.8373743e-09, 2.6407122e-09, -2.0920502e-10, -5.2981175e-11, 5.5909004e-12, 5.6133338e-13, -6.8998305e-14, -2.552273e-15, 3.4271631e-16),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
