"""US9615008B2/example-5: wide-angle lens, 8 elements, 3.53 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.53 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.3997, 0.8, (1.7725, 49.6)),  # 1
    (3.3878, 0.51, None),
    (3.2477, 0.8, (1.8061, 40.88)),
    (1.9742, 1.95, None),
    (-88.8367, 1.59, (1.95906, 17.47)),  # 5
    (-9.8507, 0.1, None),
    (11.9862, 0.8, (1.95906, 17.47)),
    (5.1965, 0.26, None),
    (4.1656, 2.2, (1.5588, 62.55)),
    (-4.0268, 1.14, None),  # 10
    (0.0, 1.78, None),  # 11: stop
    (23.0583, 1.4, (1.6968, 55.53)),
    (-7.8003, 0.65, None),
    (-3.4, 0.85, (1.95906, 17.47)),
    (-7.1574, 0.13, None),  # 15
    (20.2184, 1.2, (1.7725, 49.6)),
    (-20.2184, 0.5, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 1.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.87483817, 1.8150444e-03, -3.817403e-04, 9.4414249e-06, 3.2538774e-07),
    4: (-1.40919307, 1.5888165e-02, -6.1795846e-04, -5.9107947e-05, 1.3181776e-05),
    9: (-1.41052753, 3.0392836e-04, -1.2207436e-04, 1.0785639e-06, 2.3576003e-06),
    10: (-0.907138935, -7.300807e-04, -2.8642097e-04, 7.3438694e-05, -6.7534421e-06),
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
