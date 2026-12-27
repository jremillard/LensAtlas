"""US8531578B2/example-1: miniature camera lens, 4 elements, 0.753 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.753 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.154, 1.2, (1.83481, 42.72)),  # 1
    (3.84, 2.53, None),
    (2.887, 1.0, (1.53048, 55.72)),
    (0.693, 0.895, None),
    (1.942, 1.729, (1.6355, 23.89)),  # 5
    (-5.435, 0.671, None),
    (0.0, 0.504, None),  # 7: stop
    (3.154, 1.471, (1.53048, 55.72)),
    (-1.066, 0.9, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 10
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-30.0, -1.3364e-02, 1.3918e-03, -6.9228e-05, 1.3057e-06, 0.0),
    4: (-1.0, -1.2584e-02, -8.8066e-02, 3.7501e-02, -4.8796e-03, 0.0),
    5: (0.0, 4.6932e-02, -6.3958e-02, 2.4821e-02, -3.631e-03, 0.0),
    6: (0.0, 2.337e-02, 1.8813e-03, -2.2382e-03, -5.8927e-04, 5.1484e-04),
    8: (0.0, -8.2144e-02, 1.326e-01, -1.4095e-01, 5.9375e-02, 0.0),
    9: (-2.0, -7.4633e-02, 1.1084e-01, -5.9296e-02, 1.2612e-02, 0.0),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
