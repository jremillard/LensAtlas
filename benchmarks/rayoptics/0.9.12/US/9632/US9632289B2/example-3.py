"""US9632289B2/example-3: camera lens, 14 elements, 51.5 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 51.5 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1518.1285, 1.26, (1.84666, 23.78)),  # 1
    (26.3136, 6.5, (1.59522, 67.74)),
    (-53.5481, 0.1, None),
    (24.7803, 3.94, (1.7433, 49.33)),
    (-524.5779, 1.6, None),  # 5
    (-84.4894, 1.1, (1.73077, 40.5)),
    (19.9998, 2.44, None),
    (-42.9989, 0.94, (1.5168, 64.2)),
    (26.1261, 2.45, (1.84666, 23.78)),
    (103.2064, 9.0, None),  # 10
    (76.4558, 2.76, (1.92286, 20.88)),
    (-58.6881, 2.87, None),
    (0.0, 11.65, None),  # 13: stop
    (-27.9922, 0.96, (1.74077, 27.79)),
    (29.1623, 4.17, (1.59522, 67.74)),  # 15
    (-27.084, 0.1, None),
    (105.8903, 2.45, (1.618, 63.33)),
    (-50.4769, 1.71, None),
    (38.6341, 2.62, (1.72916, 54.68)),
    (-180.7987, 1.85, None),  # 20
    (-113.0444, 1.0, (1.69895, 30.13)),
    (25.3257, 2.4, None),
    (-38.0511, 1.6, (1.51742, 52.43)),
    (-461.91, 1.97, None),
    (-702.6803, 2.65, (1.66998, 39.27)),  # 25
    (-52.4791, 1.0, None),
    (0.0, 1.22, (1.5168, 64.2)),
    (0.0, 23.31, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    4: (0.0, -3.3491056e-05, 4.793004e-06, -8.2992155e-07, -3.7963534e-08, 1.1229057e-09, 2.9961967e-10, 2.4165618e-11, 7.1585654e-13, -1.0138865e-13, -1.967497e-14, -1.7542751e-15, -3.348833e-17, 1.9512417e-17),
    6: (0.0, 0.0, 2.4332599e-05, 0.0, -2.8442128e-07, 0.0, 1.031013e-09, 0.0, 1.4221749e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -3.7312248e-05, 3.1148247e-05, -2.1847994e-06, -1.6142985e-07, -4.4062531e-09, 1.2050734e-09, 4.5607771e-11, -1.0542759e-11, -5.3430955e-13, -2.3280524e-14, 1.8968486e-14, 1.7508796e-15, -2.280439e-16),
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
print(json.dumps(out))
