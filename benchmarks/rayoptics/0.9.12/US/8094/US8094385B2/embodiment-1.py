"""US8094385B2/embodiment-1: camera lens, 8 elements, 49.98 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 49.98 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-94.569, 2.0, (1.64769, 33.84)),  # 1
    (50.393, 7.692, None),
    (63.75, 10.162, (1.8042, 46.5)),
    (-100.274, 11.243, None),
    (49.146, 4.224, (1.90366, 31.32)),  # 5
    (108.076, 0.2, None),
    (32.136, 4.834, (1.7725, 49.62)),
    (55.051, 3.03, None),
    (76.559, 1.9, (1.6727, 32.17)),
    (21.711, 7.5, None),  # 10
    (0.0, 5.86, None),  # 11: stop
    (-23.151, 1.8, (1.72825, 28.32)),
    (46.466, 8.0, (1.72916, 54.67)),
    (-37.27, 1.007, None),
    (177.747, 5.0, (1.8061, 40.88)),  # 15
    (-45.545, 32.6, None),
    (0.0, 2.0, (1.5168, 64.2)),
    (0.0, 3.037115, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 2.62946e-06, -3.74929e-09, 1.6403e-11, -2.65065e-14),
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
