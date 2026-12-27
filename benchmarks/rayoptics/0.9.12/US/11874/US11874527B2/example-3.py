"""US11874527B2/example-3: camera lens, 14 elements, 40.14 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 40.14 / 1.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.741, 3.92, (1.7725, 49.6)),  # 1
    (-851.47, 0.15, None),
    (28.94, 6.73, (1.83481, 42.7)),
    (53.453, 1.56, None),
    (81.904, 3.28, (1.72047, 34.7)),  # 5
    (18.258, 7.54, None),
    (0.0, 5.08, None),  # 7: stop
    (-27.317, 1.39, (1.738, 32.3)),
    (29.595, 8.79, (1.881, 40.1)),
    (-31.996, 2.12, None),  # 10
    (-21.263, 2.52, (1.72047, 34.7)),
    (-82.521, 0.15, None),
    (723.827, 7.1, (1.59522, 67.7)),
    (-28.93, 0.15, None),
    (625.332, 4.12, (1.7725, 49.5)),  # 15
    (-56.842, 2.64, None),
    (46.285, 3.75, (2.001, 29.1)),
    (168.332, 1.34, None),
    (-365.708, 1.2, (1.70154, 41.2)),
    (27.525, 5.46, (1.9165, 31.6)),  # 20
    (87.039, 0.18, None),
    (59.557, 1.15, (1.94594, 18)),
    (27.818, 3.83, None),
    (176.644, 1.2, (1.85478, 24.8)),
    (67.243, 5.89, (1.6968, 55.5)),  # 25
    (-77.318, 8.0, None),
    (0.0, 2.5, (1.51633, 64.1)),
    (0.0, 2.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.0, -2.77448e-06, -3.60131e-10, -1.23803e-11, 4.76619e-14, -6.88926e-17),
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
