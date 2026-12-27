"""US9615008B2/example-6: wide-angle lens, 8 elements, 3.53 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.53 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.8116, 1.2, (1.6516, 58.55)),  # 1
    (3.6107, 1.2, None),
    (8.9516, 1.09, (1.816, 46.62)),
    (3.1995, 1.6, None),
    (-11.4859, 1.31, (1.92286, 18.9)),  # 5
    (-7.8453, 0.5, None),
    (9.6912, 1.0, (1.92286, 18.9)),
    (5.6069, 0.2, None),
    (4.4446, 2.2, (1.618, 63.33)),
    (-4.8024, 2.07, None),  # 10
    (0.0, 1.57, None),  # 11: stop
    (35.659, 1.3, (1.6516, 58.55)),
    (-6.4448, 0.51, None),
    (-3.4901, 0.89, (1.92286, 18.9)),
    (-7.5187, 0.35, None),  # 15
    (8.4389, 1.2, (1.7725, 49.6)),
    (26.3446, 0.5, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 1.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.68190007, 2.0245006e-04, -2.5975151e-04, 5.4126102e-05, -6.0807833e-06),
    10: (-1.10259789, -1.1440198e-03, -1.8507498e-05, 5.8756545e-06, -2.2579352e-06),
    16: (-0.09822808, -1.1399164e-05, 8.9973033e-06, -4.6020249e-07, -6.7417324e-08),
    17: (24.628238, 1.5338862e-04, -1.2230657e-05, -2.9515004e-07, -8.7710904e-08),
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
