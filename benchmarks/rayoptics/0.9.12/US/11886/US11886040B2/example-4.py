"""US11886040B2/example-4: camera lens, 8 elements, 16.5 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.5 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.5892, 2.0, (1.788, 47.4)),  # 1
    (23.85607, 12.34838, None),
    (1131.71835, 3.0, (1.5168, 64.2)),
    (38.16222, 28.38847, None),
    (173.87968, 20.0, (1.58313, 59.4)),  # 5
    (-53.91883, 0.5, None),
    (54.96266, 13.33122, (1.755, 52.3)),
    (-187.02181, 1.0, None),
    (0.0, 20.0, None),  # 9: stop
    (-21.10834, 3.0, (1.95906, 17.5)),  # 10
    (68.21153, 3.0, None),
    (181.55923, 10.0, (1.801, 35)),
    (-28.48193, 0.1, None),
    (51.01095, 8.0, (1.8061, 40.9)),
    (-38.72697, 1.71479, None),  # 15
    (-73.63577, 2.0, (1.95906, 17.5)),
    (-227.70763, 15.0, None),
    (0.0, 3.6, (1.5168, 64.2)),
    (0.0, 3.05424, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, 9.1763838e-06, -5.0974125e-06, -7.545051e-08, 5.0458251e-10),
    15: (0.0, 1.7526573e-05, 2.0947244e-06, -4.1101912e-08, 1.2250383e-09),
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
