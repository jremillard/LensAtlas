"""US9615008B2/example-4: wide-angle lens, 8 elements, 3.51 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 3.51 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.2922, 1.2, (1.788, 47.37)),  # 1
    (3.3941, 1.05, None),
    (3.3009, 0.8, (1.7703, 47.4)),
    (2.103, 1.93, None),
    (-29.1194, 1.86, (1.92286, 18.9)),  # 5
    (-10.4715, 0.16, None),
    (5.9243, 0.8, (1.92286, 18.9)),
    (3.8686, 0.85, None),
    (6.3288, 2.2, (1.62041, 60.29)),
    (-4.8444, 1.65, None),  # 10
    (0.0, 0.7, None),  # 11: stop
    (-53.1201, 1.3, (1.691, 54.82)),
    (-4.8861, 0.5, None),
    (-3.4, 0.8, (1.95906, 17.47)),
    (-6.1346, 0.1, None),  # 15
    (47.5527, 1.2, (1.72916, 54.68)),
    (-18.1777, 0.5, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 3.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.86587267, 2.4299088e-03, -5.8217083e-04, 5.8152821e-06, 6.2822673e-07),
    4: (-1.75612206, 1.9345987e-02, -1.5833305e-03, -3.4080973e-05, 7.5602547e-06),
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
