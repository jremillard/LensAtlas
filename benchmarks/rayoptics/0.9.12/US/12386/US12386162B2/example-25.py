"""US12386162B2/example-25: camera lens, 9 elements, 50.81 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 50.81 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-48.70279, 2.0, (1.6727, 32.2)),  # 1
    (958.65257, 2.567, None),
    (-87.1805, 3.5, (1.72916, 54.6)),
    (-45.33683, 0.1, None),
    (28.25675, 6.5, (1.7725, 49.6)),  # 5
    (735.50092, 0.365, None),
    (28.50942, 2.465, (1.6727, 32.2)),
    (19.47871, 6.238, None),
    (0.0, 14.286, None),  # 9: stop
    (-21.86257, 2.0, (1.497, 81.6)),  # 10
    (-18.15776, 0.5, None),
    (-17.46272, 1.1, (1.6727, 32.2)),
    (-78.54612, 0.2, None),
    (259.64263, 6.5, (1.75501, 51.2)),
    (-23.47358, 11.261, None),  # 15
    (45.54867, 2.5, (1.94595, 18)),
    (56.06952, 6.419, None),
    (-49.21248, 1.9, (1.84666, 23.8)),
    (0.0, 7.0, None),
    (0.0, 1.6, (1.5168, 63.9)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.06009e-06, -3.83923e-09, 3.08021e-12, -1.31813e-14),
    14: (0.0, -2.38445e-06, -7.07397e-10, 4.93804e-11, -6.99716e-14),
    15: (0.0, 6.0725e-06, 1.41158e-08, -5.03385e-11, 2.68237e-13),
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
