"""Immersion lithography system with 2 mirrors, 4:1, NA 1.04, second example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.306  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 72.14497  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 9.57585e-09, 7.0969e-13, 1.30845e-16, -5.52152e-22, 4.46914e-25, -2.07483e-29),
    5: (0.0, 1.16631e-08, 6.70616e-13, -1.87976e-17, 1.71587e-20, -2.34827e-24, 1.90285e-28),
    9: (0.0, 1.16631e-08, 6.70616e-13, -1.87976e-17, 1.71587e-20, -2.34827e-24, 1.90285e-28),
    16: (0.0, -4.06017e-08, 2.22513e-12, -9.05e-17, 3.29839e-21, -7.46596e-26, 1.06948e-30),
    17: (0.0, -6.69592e-08, 1.42455e-12, -5.65516e-17, 2.48078e-21, -2.91653e-26, 1.53981e-31),
    21: (0.0, -7.97186e-08, -1.32969e-12, -1.98377e-17, -4.95016e-21, 2.53886e-25, -4.16817e-29),
    25: (0.0, -1.55844e-08, 7.27672e-14, 1.906e-18, 1.21465e-23, -7.56829e-29, 1.86889e-32),
    39: (0.0, -6.91993e-11, 7.80595e-14, 3.31216e-18, -1.39159e-22, 3.69991e-27, -4.01347e-32),
    43: (0.0, 8.30019e-08, 1.24781e-11, -9.26768e-16, 1.08933e-18, -3.01514e-22, 5.41882e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (295.66131, 46.03088, 1.5603261),  # 1
    (-228.07826, 1.02581, None),
    (847.63618, 40.34103, 1.5603261),
    (-207.90948, 124.65407, None),
    (-154.57886, 13.0, 1.5014548),  # 5
    (-667.19164, 9.5858, None),
    (-209.52775, -9.5858, "mirror"),
    (-667.19164, -13.0, 1.5014548),
    (-154.57886, -109.65407, None),
    (2517.52751, 147.23986, "mirror"),  # 10
    (-357.71318, 41.75496, 1.5603261),
    (-196.81705, 1.0, None),
    (8379.53651, 40.0, 1.5603261),
    (-454.8102, 8.23083, None),
    (206.30063, 58.07852, 1.5603261),  # 15
    (367.14898, 24.95516, None),
    (258.66863, 20.0, 1.5603261),
    (272.27694, 274.16477, None),
    (671.4237, 49.62123, 1.5603261),
    (225.79907, 35.51978, None),  # 20
    (-283.63484, 15.10751, 1.5603261),
    (261.37852, 56.71822, None),
    (-1947.68869, 54.63076, 1.5603261),
    (-227.05849, 5.77639, None),
    (788.97953, 15.54026, 1.5603261),  # 25
    (460.12935, 18.83954, None),
    (1925.75038, 56.54051, 1.5603261),
    (-295.06884, 1.0, None),
    (861.21046, 52.50515, 1.5603261),
    (-34592.86759, 1.0, None),  # 30
    (614.86639, 37.34179, 1.5603261),
    (39181.66426, 1.0, None),
    (0.0, 46.2752, None),
    (-11881.91854, 30.0, 1.5603261),
    (-631.95129, 1.0, None),  # 35
    (1465.88641, 39.89113, 1.5603261),
    (-542.10144, 1.0, None),
    (336.45791, 34.80369, 1.5603261),
    (2692.15238, 1.0, None),
    (112.42843, 43.53915, 1.5603261),  # 40
    (189.75478, 1.0, None),
    (149.91358, 42.41577, 1.5014548),
    (107.28888, 1.06533, None),
    (90.28791, 31.06087, 1.5014548),
    (0.0, 1.0, 1.47),  # 45
    (0.0, 3.0, 1.5603261),
    (0.0, 5.0, 1.47),  # 47
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
