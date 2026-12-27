"""US9239452B2/example-2: camera lens, 12 elements, 12.499 mm, f/1.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 12.499 / 1.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.254, 4.39, (1.497, 81.6)),  # 1
    (587.302, 0.1, None),
    (32.734, 1.4, (1.8, 29.9)),
    (23.371, 6.8, (1.497, 81.6)),
    (318.238, 5.685, None),  # 5
    (-114.452, 1.0, (1.60562, 43.7)),
    (11.866, 4.483, None),
    (-26.375, 2.0, (1.51742, 52.4)),
    (14.492, 3.0, (1.84666, 23.8)),
    (56.659, 22.046, None),  # 10
    (0.0, 1.954, None),  # 11: stop
    (19.582, 8.1, (1.497, 81.6)),
    (-9.337, 2.44, (1.48749, 70.2)),
    (-30.275, 0.808, None),
    (-16.285, 4.0, (1.62004, 36.3)),  # 15
    (-32.597, 4.554, None),
    (12.868, 6.5, (1.56865, 58.6)),
    (-21.403, 1.604, None),
    (-24.134, 3.0, (1.69895, 30.1)),
    (9.794, 1.651, None),  # 20
    (12.971, 4.339, (1.7725, 49.6)),
    (-101.969, 8.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 1.195, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    17: (0.02879, -1.968e-05, -2.533e-07, 4.861e-09, -1.032e-10, -7.857e-14, -3.591e-17, -1.3e-20, -4.125e-24),
    18: (3.84403, 1.282e-04, 5.017e-08, -1.304e-09, -5.418e-13, -1.148e-16, -1.113e-20, 2.487e-24, 1.792e-27),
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
