"""Television zoom lens, 32 elements, 6.77461 to 175.6784 mm, f/1.57 to 2.305. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.34  # no value depends on it

POSITIONS = {  # d24, d32, d41, d62
    1: (3.88136, 167.68175, 2.63908, 13.83159),
    2: (100.2665, 2.13857, 71.79713, 13.93859),
}


def rows(d24, d32, d41, d62):
    """Surfaces 1 to 62: radius (0 is flat), thickness, index."""
    return [
        (648.381, 4.3, 1.72572),  # 1
        (108.999, 33.402, None),
        (-635.382, 4.1, 1.729),
        (1706.847, 11.666, None),
        (-271.842, 3.8, 1.71633),  # 5
        (579.442, 1.0, None),
        (288.559, 14.117, 1.80518),
        (-1353.919, 2.239, None),
        (-1518.335, 3.6, 1.80518),
        (614.53, 1.701, None),  # 10
        (958.971, 21.241, 1.43875),
        (-180.182, 0.12, None),
        (1282.195, 9.695, 1.43875),
        (-445.816, 33.116, None),
        (228.244, 17.893, 1.43387),  # 15
        (-538.652, 0.12, None),
        (255.309, 3.8, 1.70325),
        (126.623, 1.387, None),
        (133.231, 25.187, 1.43387),
        (-524.237, 0.12, None),  # 20
        (254.49, 13.808, 1.497),
        (-739.542, 0.12, None),
        (123.736, 8.219, 1.497),
        (191.537, d24, None),
        (106.69, 2.0, 1.741),  # 25
        (42.413, 8.173, None),
        (-79.293, 2.0, 1.713),
        (237.397, 3.815, None),
        (-82.533, 2.0, 1.713),
        (84.713, 9.407, 1.80518),  # 30
        (-51.341, 2.0, 1.804),
        (626.802, d32, None),
        (4286.374, 4.615, 1.43875),
        (-145.75, 0.12, None),
        (395.171, 5.253, 1.43875),  # 35
        (-174.447, 0.12, None),
        (181.985, 2.0, 1.84666),
        (80.353, 10.308, 1.497),
        (-159.387, 0.12, None),
        (92.016, 7.13, 1.497),  # 40
        (-516.589, d41, None),
        (0.0, 7.102, None),
        (-57.956, 2.0, 1.72916),
        (34.41, 6.639, 1.80518),
        (-138.394, 1.899, None),  # 45
        (-44.95, 3.962, 1.80518),
        (-32.627, 4.745, 1.804),
        (228.236, 3.355, None),
        (-109.209, 13.968, 1.717),
        (-44.661, 7.981, None),  # 50
        (262.863, 5.378, 1.883),
        (76.659, 0.124, None),
        (55.825, 9.097, 1.48749),
        (-72.266, 0.251, None),
        (96.883, 5.55, 1.80809),  # 55
        (32.158, 8.348, 1.497),
        (-92.976, 0.121, None),
        (68.14, 8.838, 1.48749),
        (688.662, 0.0, None),
        (0.0, 33.0, 1.60859),  # 60
        (0.0, 13.2, 1.51633),
        (0.0, d62, None),  # 62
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
