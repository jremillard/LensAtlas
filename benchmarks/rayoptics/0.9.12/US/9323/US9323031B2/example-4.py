"""US9323031B2/example-4: wide-angle lens, 7 elements, 2.14 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 2.14 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.4144, 1.0, (1.7433, 49.33)),  # 1
    (3.1692, 1.42, None),
    (15.0866, 0.8, (1.7725, 49.6)),
    (2.7907, 1.98, None),
    (12.3356, 1.72, (1.95906, 17.47)),  # 5
    (-12.3356, 0.1, None),
    (4.5066, 0.8, (1.95906, 17.47)),
    (2.341, 0.24, None),
    (2.9972, 3.34, (1.48749, 70.23)),
    (-2.9972, 0.1, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (5.0625, 2.11, (1.48749, 70.23)),
    (-5.0625, 0.18, None),
    (-3.155, 1.1, (1.95906, 17.47)),
    (-5.6031, 0.5, None),  # 15
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.313101e-03, -2.11715e-05, -1.352443e-06, 5.112565e-08),
    2: (0.0, 7.399371e-04, 7.609162e-06, 3.678594e-05, -8.002525e-06),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
