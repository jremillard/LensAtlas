"""US11841486B2/example-3: camera lens, 12 elements, 49.549 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 49.549 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-138.62827, 2.4, (1.54072, 47.23)),  # 1
    (58.55723, 10.03, None),
    (75.89616, 11.8, (1.59282, 68.62)),
    (-105.01257, 0.2, None),
    (45.45982, 10.8, (1.59282, 68.62)),  # 5
    (399.21443, 0.6, None),
    (44.95362, 4.32, (1.95906, 17.47)),
    (63.84817, 0.6, None),
    (36.12697, 5.27, (1.788, 47.52)),
    (60.177, 1.8, (1.89286, 20.36)),  # 10
    (31.65635, 4.565, None),
    (177.12407, 1.52, (1.80809, 22.76)),
    (27.86122, 6.406, None),
    (0.0, 11.466, None),  # 14: stop
    (-14.64464, 2.55, (1.68863, 31.2)),  # 15
    (-18.73058, 0.2, None),
    (49.66071, 6.45, (1.883, 39.22)),
    (-32.522, 1.21, (1.69895, 30.05)),
    (32.522, 0.82, None),
    (42.22428, 8.8, (1.883, 39.22)),  # 20
    (-28.754, 1.21, (1.62005, 36.35)),
    (-178.14293, 14.401, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, 5.0823068e-05, 5.6696216e-06, -1.1665918e-06, 2.3011235e-07, -8.5462646e-09, -3.987199e-09, 5.8946218e-10, 6.8551648e-12, -7.4371184e-12, 3.9451971e-13, 3.7621265e-14, -4.2785117e-15, -2.5668735e-17, 1.8252095e-17, -4.3536351e-19, -2.9072588e-20, 1.1528202e-21),
    16: (0.0, 3.9661172e-05, 7.3155985e-06, -1.924187e-06, 2.0632606e-07, 2.7709406e-08, -6.9926396e-09, -2.2702122e-11, 9.8429055e-11, -3.5432557e-12, -7.7218349e-13, 4.3918443e-14, 3.5209637e-15, -2.5005394e-16, -8.7077803e-18, 7.1579377e-19, 9.0040531e-21, -8.3059544e-22),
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
