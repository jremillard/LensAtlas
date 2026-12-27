"""US9405107B2/example-5: telephoto lens, 20 elements, 85.03 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 85.03 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (126.6565, 3.2, (1.8061, 40.92)),  # 1
    (80.0446, 15.0, (1.497, 81.54)),
    (-819.4663, 23.65, None),
    (124.973, 3.2, (1.80518, 25.42)),
    (88.6055, 11.09, (1.497, 81.54)),  # 5
    (3326.3024, 0.5, None),
    (111.1353, 8.96, (1.497, 81.54)),
    (-1851.8881, 5.66, None),
    (-111.3108, 2.5, (1.51633, 64.14)),
    (75.5822, 5.1, None),  # 10
    (-249.4503, 6.34, (1.80518, 25.42)),
    (-53.19, 2.5, (1.6727, 32.1)),
    (-224.6834, 2.39, None),
    (570.3478, 2.0, (1.6968, 55.53)),
    (30.4677, 4.85, (1.80518, 25.42)),  # 15
    (67.5947, 3.96, None),
    (-87.5197, 1.7, (1.804, 46.58)),
    (221.8103, 57.85, None),
    (123.6653, 5.17, (1.6968, 55.53)),
    (-122.2231, 0.2, None),  # 20
    (51.0461, 5.72, (1.6968, 55.53)),
    (438.763, 0.2, None),
    (44.795, 9.0, (1.497, 81.54)),
    (-67.1466, 1.7, (1.8061, 33.27)),
    (57.7632, 5.19, None),  # 25
    (0.0, 8.6, None),  # 26: stop
    (96.6742, 4.65, (1.80518, 25.42)),
    (-71.7566, 0.27, None),
    (-1385.6667, 1.5, (1.80518, 25.42)),
    (24.8402, 4.84, None),  # 30
    (42.9357, 11.02, (1.64769, 33.79)),
    (-21.4586, 1.7, (1.8061, 40.92)),
    (61.2464, 17.23, None),
    (38.7952, 6.26, (1.51633, 64.14)),
    (-727.9122, 26.8, None),  # 35
    (0.0, 2.3, (1.51633, 64.14)),
    (0.0, 5.04, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    9: (-18.89084, -1.119062e-06, -6.1560835e-10, 7.7734376e-10, 2.8832307e-11, -8.3740814e-13, -6.2654221e-14, 5.6564295e-17, 1.4858024e-16, -3.1209113e-18),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
