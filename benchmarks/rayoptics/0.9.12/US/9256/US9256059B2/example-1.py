"""US9256059B2/example-1: camera lens, 18 elements, 18.5 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 18.5 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.466, 2.3, (1.72916, 54.67)),  # 1
    (22.882, 5.75, None),
    (42.477, 0.08, (1.514, 53)),
    (31.616, 1.8, (1.72916, 54.67)),
    (19.407, 7.62, None),  # 5
    (201.373, 1.73, (1.8042, 46.5)),
    (27.873, 0.08, (1.514, 53)),
    (23.059, 6.63, None),
    (39.97, 5.45, (1.68893, 31.16)),
    (-175.401, 26.97, None),  # 10
    (49.393, 2.0, (1.80518, 25.46)),
    (25.904, 0.01, (1.514, 42.8)),
    (25.904, 4.84, (1.64769, 33.84)),
    (-302.784, 6.15, None),
    (0.0, 1.9, None),  # 15: stop
    (18.791, 8.37, (1.497, 81.61)),
    (-46.108, 0.01, (1.514, 42.8)),
    (-46.108, 1.0, (1.72916, 54.67)),
    (1198.193, 1.0, None),
    (38.088, 1.0, (1.8042, 46.5)),  # 20
    (11.617, 0.01, (1.514, 42.8)),
    (11.617, 7.85, (1.497, 81.61)),
    (-13.915, 0.01, (1.514, 42.8)),
    (-13.915, 1.0, (1.72916, 54.67)),
    (63.311, 1.21, None),  # 25
    (999.995, 4.41, (1.58313, 59.39)),
    (-21.943, 37.7, None),
    (0.0, 1.9, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (1.487, 1.168e-05, -4.148e-09, 1.101e-12, 1.894e-14, -2.952e-17, -9.759e-21),
    8: (-4.715, 3.7e-05, -1.31e-07, 2.082e-10, -3.243e-13, 1.792e-17, -9.759e-21),
    26: (0.0, 2.136e-05, 1.939e-07, 1.663e-09, 1.02e-11, 0.0, 0.0),
    27: (-10.003, -9.654e-05, 1.095e-06, -7.277e-09, 5.471e-11, 0.0, 0.0),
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
