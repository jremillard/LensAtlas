"""US9531942B2/example-4: camera lens, 10 elements, 56.73 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 56.73 / 1.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (128.37, 2.46, (1.6968, 55.5)),  # 1
    (265.79, 0.15, None),
    (38.58, 6.84, (1.59282, 68.6)),
    (151.21, 0.15, None),
    (32.44, 3.48, (1.497, 81.6)),  # 5
    (42.87, 0.15, None),
    (26.34, 8.63, (1.497, 81.6)),
    (55.73, 0.5, None),
    (67.07, 4.06, (1.6727, 32.1)),
    (15.01, 5.76, None),  # 10
    (0.0, 9.8, None),  # 11: stop
    (-23.63, 3.72, (1.8061, 40.9)),
    (-37.53, 0.17, None),
    (155.81, 6.42, (1.95375, 32.3)),
    (-16.68, 1.08, (1.76182, 26.5)),  # 15
    (24.02, 5.3, (1.95375, 32.3)),
    (0.0, 0.83, None),
    (83.25, 2.14, (2.00069, 25.5)),
    (249.6, 10.0, None),
    (0.0, 2.8, (1.5168, 64.2)),  # 20
    (0.0, 3.540938, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (-1.0, 6.4630286e-06, 1.0670362e-05, -2.0763456e-06, 1.2896918e-07, 2.6103662e-09, -3.3670462e-10, -2.3398034e-11, -3.7339644e-13, 5.0851514e-14, 5.6050217e-15, 3.2955709e-16, 1.0795749e-17, -2.4467662e-19, -7.9345536e-20, -8.8158978e-21, -7.6335102e-22, -5.8620456e-23, -4.1934292e-24),
    13: (-1.0, 3.0945225e-05, 5.9764825e-06, 1.0955266e-06, -1.0398627e-07, -8.4538472e-10, 3.5832138e-10, 2.1720451e-11, 2.3353743e-13, -5.944428e-14, -6.2388575e-15, -3.8333518e-16, -1.5678501e-17, -1.7558536e-19, 4.4642446e-20, 6.0574364e-21, 5.5002855e-22, 4.2532673e-23, 3.0067592e-24),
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
