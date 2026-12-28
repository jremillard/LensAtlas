"""US7239457B2/embodiment-2: wide-angle lens, 6 elements, 3.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.5 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (300.0, 1.1, (1.768, 49.2)),  # 1
    (3.74, 2.6, None),
    (0.0, 6.2, (1.7521, 25.1)),
    (0.0, 0.45, None),
    (14.1, 2.0, (1.8467, 23.8)),  # 5
    (-67.8, 2.5, None),
    (0.0, 0.55, None),  # 7: stop
    (11.81, 3.0, (1.7292, 54.7)),
    (-4.04, 0.85, (1.8052, 25.5)),
    (-17.93, 3.9, None),  # 10
    (25.39, 2.5, (1.64, 60.2)),
    (-6.0, 0.9, (1.7308, 40.5)),
    (-9.533, 1.5, None),
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 1.406328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.56, 1.514e-03, -1.7609e-06, -6.5764e-07, 3.1315e-08),
    13: (0.0, 1.791e-03, 5e-06, 1.5e-06, -2.5109e-08),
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
