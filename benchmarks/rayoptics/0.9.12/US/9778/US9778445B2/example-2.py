"""US9778445B2/example-2: zoom lens, 25 elements, 13.243 to 479.08 mm, f/2.53 to 7.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d8, d17, d24, d27
    1: (13.243, 2.53, 3.615, 83.814, 3.0, 46.885),
    2: (66.182, 4.11, 51.808, 35.621, 21.175, 28.71),
    3: (479.08, 7.07, 85.808, 1.621, 47.332, 2.553),
}


def rows(d8, d17, d24, d27):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.63107, 2.156, (1.54224, 64.67)),  # 1
        (52.93354, 17.005, (1.497, 81.54)),
        (-758.6804, 0.1, None),
        (83.76092, 2.0, (1.83892, 43.42)),
        (51.74014, 11.219, (1.497, 81.54)),  # 5
        (4941.5658, 2.056, None),
        (-359.85288, 2.892, (1.58913, 61.13)),
        (282.28376, d8, None),
        (-244.28151, 1.0, (1.70359, 56.32)),
        (53.86953, 3.091, None),  # 10
        (-105.93134, 1.0, (1.71299, 53.87)),
        (63.01961, 1.0, None),
        (28.55991, 4.155, (1.93584, 18.3)),
        (68.64705, 0.81, (1.76795, 51.21)),
        (27.38442, 4.593, None),  # 15
        (-72.74801, 0.8, (1.70674, 49.8)),
        (97.00714, d17, None),
        (120.27933, 4.011, (1.59349, 67)),
        (-33.13104, 1.162, (1.58278, 59)),
        (-55.91667, 9.215, None),  # 20
        (57.16094, 3.653, (1.71985, 55.51)),
        (-30.61215, 0.8, (1.89828, 27.7)),
        (-103.79744, 3.0, None),
        (0.0, d24, None),  # 24: stop
        (-44.34142, 0.81, (1.87236, 40.76)),  # 25
        (14.53073, 2.588, (1.97664, 26.2)),
        (43.39989, d27, None),
        (23.61535, 4.623, (1.497, 81.54)),
        (-82.4096, 0.263, None),
        (40.09191, 1.2, (1.79333, 48.67)),  # 30
        (15.95913, 5.537, (1.5258, 63.89)),
        (-34.32984, 0.193, None),
        (-29.15246, 0.8, (1.79915, 39.9)),
        (28.11087, 2.966, (1.58257, 65.15)),
        (-60.94183, 0.1, None),  # 35
        (43.7533, 3.648, (1.61488, 56.94)),
        (-26.64577, 0.8, (1.7799, 50.01)),
        (-101.9243, 10.0, None),
        (-61.37342, 0.8, (1.78654, 49.35)),
        (9.27079, 3.291, (1.72979, 29.84)),  # 40
        (6403.39586, 5.0, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 11.988, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
