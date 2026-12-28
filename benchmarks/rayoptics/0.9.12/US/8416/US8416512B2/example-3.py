"""US8416512B2/example-3: camera lens, 14 elements, 24.68 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 24.68 / 1.43

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    4: (-0.5899, 2.49784e-06, -2.9453434e-08, 2.5768918e-10, -1.4009078e-12, 4.3225532e-15, -7.2151872e-18, 4.9023334e-21),
    21: (1.4546, 1.8775703e-05, 8.1063935e-09, 5.2993933e-11, -2.7772358e-13, -1.7561293e-16, 2.955239e-18, -4.8207586e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.969, 2.07, (1.8061, 33.27)),  # 1
    (23.964, 5.22, None),
    (31.781, 2.5, (1.7725, 49.36)),
    (21.18, 17.448, None),
    (-37.75, 4.66, (1.60311, 60.69)),  # 5
    (-41.635, 3.0, None),
    (50.868, 7.1, (1.80518, 25.46)),
    (-534.811, 4.971, None),
    (-1096.936, 1.6, (1.497, 81.61)),
    (45.581, 3.985, None),  # 10
    (35.542, 7.985, (1.72916, 54.67)),
    (-74.565, 0.15, None),
    (-358.953, 5.0, (1.60625, 63.71)),
    (-32.99, 0.01, (1.514, 42.83)),
    (-32.99, 1.1, (1.6727, 32.17)),  # 15
    (69.897, 4.126, None),
    (0.0, 6.229, None),  # 17: stop
    (-22.523, 1.2, (1.71736, 29.5)),
    (46.362, 0.01, (1.514, 42.83)),
    (46.362, 5.093, (1.7725, 49.36)),  # 20
    (-54.645, 1.088, None),
    (214.22, 6.496, (1.59319, 67.9)),
    (-30.894, 0.15, None),
    (-49.484, 3.845, (1.6968, 55.46)),
    (-30.653, 37.86, None),  # 25
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
