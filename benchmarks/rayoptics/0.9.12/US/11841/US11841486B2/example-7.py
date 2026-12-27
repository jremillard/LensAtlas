"""US11841486B2/example-7: camera lens, 13 elements, 48.22 mm, f/1.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 48.22 / 1.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-204.30501, 2.8, (1.81294, 24.35)),  # 1
    (81.96794, 13.01, None),
    (137.60012, 7.0, (2.1042, 17.02)),
    (-656.31103, 3.75, None),
    (69.54614, 12.0, (1.57265, 62.21)),  # 5
    (267.60481, 0.193, None),
    (88.85695, 9.422, (1.43875, 94.66)),
    (-2937.87944, 0.1, None),
    (96.07701, 5.0, (1.43875, 94.66)),
    (181.83582, 0.1, None),  # 10
    (33.17157, 12.0, (1.883, 39.22)),
    (-374.98026, 1.51, (1.7653, 26.82)),
    (66.58003, 1.5, None),
    (97.44593, 1.5, (1.9672, 17.42)),
    (21.58463, 7.0, None),  # 15
    (0.0, 10.1, None),  # 16: stop
    (-22.85203, 1.1, (1.56026, 43.7)),
    (22.46642, 7.4, (1.883, 39.22)),
    (-31.8344, 1.0, None),
    (-30.58326, 1.8, (1.66113, 32.78)),  # 20
    (340.35421, 0.1, None),
    (55.88143, 6.486, (1.81271, 42.14)),
    (-26.2903, 1.21, (1.70642, 29.68)),
    (-49.33676, 14.973, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    20: (0.0, -2.1813953e-05, 5.5899615e-06, 8.3363623e-08, -1.9184059e-07, 1.9586298e-08, 2.8981856e-09, -6.6105638e-10, -1.9888631e-11, 1.0581175e-11, 8.0018964e-15, -9.7926487e-14, 7.505578e-16, 5.339813e-16, -4.299277e-18, -1.5949215e-18, 7.7287369e-21, 2.0144963e-21),
    21: (0.0, 5.6632078e-06, 4.4402595e-06, -4.7071845e-07, 1.598253e-08, 6.7572477e-09, -1.5590421e-09, -1.1726148e-11, 2.4116692e-11, -4.5950671e-13, -1.8648724e-13, 3.8358049e-15, 7.9215688e-16, -7.7662214e-18, -1.7496474e-18, -2.1852378e-20, 1.5557319e-21, 7.8155637e-23),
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
