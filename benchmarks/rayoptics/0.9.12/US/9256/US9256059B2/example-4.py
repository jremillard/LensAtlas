"""US9256059B2/example-4: camera lens, 18 elements, 18.5 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 18.5 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.832, 2.3, (1.72916, 54.67)),  # 1
    (22.758, 5.71, None),
    (41.464, 0.08, (1.514, 53)),
    (31.0, 1.9, (1.72916, 54.67)),
    (19.022, 7.8, None),  # 5
    (217.416, 1.89, (1.8042, 46.5)),
    (29.74, 0.08, (1.514, 53)),
    (24.392, 7.15, None),
    (42.198, 5.19, (1.68893, 31.16)),
    (-191.291, 26.89, None),  # 10
    (43.386, 2.0, (1.80518, 25.46)),
    (25.144, 0.01, (1.514, 42.8)),
    (25.144, 3.83, (1.64769, 33.84)),
    (-1413.103, 6.06, None),
    (0.0, 1.9, None),  # 15: stop
    (20.205, 6.61, (1.497, 81.61)),
    (-31.13, 0.01, (1.514, 42.8)),
    (-31.13, 2.5, (1.72916, 54.67)),
    (-147.824, 1.0, None),
    (41.294, 1.37, (1.7725, 49.62)),  # 20
    (11.607, 0.01, (1.514, 42.8)),
    (11.607, 7.37, (1.497, 81.61)),
    (-18.185, 0.01, (1.514, 42.8)),
    (-18.185, 2.0, (1.7725, 49.62)),
    (60.429, 1.24, None),  # 25
    (999.957, 4.24, (1.58313, 59.39)),
    (-23.539, 37.7, None),
    (0.0, 1.9, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (2.501, 9.645e-06, -4.182e-09, -8.855e-12, -1.018e-14, -2.952e-17, -9.759e-21),
    8: (-5.646, 3.812e-05, -1.391e-07, 1.895e-10, -2.501e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.251e-05, 1.967e-07, 1.352e-09, 1.091e-11, 0.0, 0.0),
    27: (-12.375, -9.225e-05, 1.138e-06, -7.236e-09, 5.015e-11, 0.0, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
