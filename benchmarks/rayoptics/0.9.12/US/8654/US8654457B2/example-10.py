"""US8654457B2/example-10: miniature camera lens, 5 elements, 1.064 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.064 / 2.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.14, 0.6, (1.883, 40.8)),  # 1
    (5.65, 3.43, None),
    (7.0, 0.99, (1.531, 56)),
    (1.0, 1.2, None),
    (2.27, 2.28, (1.583, 30.48)),  # 5
    (-9.57, 0.63, None),
    (0.0, 0.37, None),  # 7: stop
    (5.04, 1.68, (1.531, 56)),
    (-0.92, 0.1, None),
    (-12.75, 0.6, (1.583, 30.48)),  # 10
    (2.09, 0.59, None),
    (0.0, 0.5, (1.564, 47)),
    (0.0, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-30.0, -4.04e-03, 2.05e-04, -7.16e-06, 2.99e-07),
    4: (-2.3, 1.16e-01, -3.81e-02, 3.62e-03, 2.7e-04),
    5: (-3.4, 2.2e-02, 2.44e-03, -4.32e-03, 1.27e-03),
    6: (0.0, 1.6e-02, 1.03e-03, 1.56e-03, -1.17e-03),
    8: (0.0, -5.8e-02, 3.49e-02, -2.69e-02, 1.92e-02),
    9: (-2.4, -4.7e-02, -3.35e-02, 1.38e-02, 0.0),
    10: (-20.0, -9.8e-02, -7.98e-03, 5.8e-03, 0.0),
    11: (-19.1, -1.04e-01, 2.28e-02, -7.74e-04, -9.56e-04),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
