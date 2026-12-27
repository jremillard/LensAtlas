"""US11187877B2/example-6: zoom lens, 26 elements, 9.836 to 398.368 mm, f/2.08 to 3.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d4, d10, d12, d20, d25
    1: (9.836, 2.08, 10.415, 1.909, 1.183, 114.193, 4.604),
    2: (19.561, 2.08, 7.915, 28.043, 18.374, 71.719, 6.252),
    3: (398.368, 3.96, 10.415, 86.333, 31.044, 3.248, 1.264),
}


def rows(d4, d10, d12, d20, d25):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2135.84708, 3.0, (1.85585, 42.42)),  # 1
        (161.76613, 1.5, None),
        (165.15649, 14.04, (1.43387, 95.18)),
        (-491.59362, d4, None),
        (209.94752, 7.819, (1.43875, 94.66)),  # 5
        (4817.06994, 0.12, None),
        (163.01598, 11.585, (1.43875, 94.66)),
        (-908.43097, 0.131, None),
        (106.2694, 9.291, (1.43875, 94.66)),
        (297.48273, d10, None),  # 10
        (444.13837, 1.2, (1.497, 81.54)),
        (236.80321, d12, None),
        (293.11041, 1.2, (1.883, 40.76)),
        (22.09362, 6.722, None),
        (-83.78899, 4.857, (1.87856, 20.77)),  # 15
        (-23.59636, 0.96, (1.87894, 40.11)),
        (208.30595, 0.12, None),
        (37.63915, 8.264, (1.69514, 31.94)),
        (-48.71217, 0.96, (1.91079, 35.26)),
        (154.94337, d20, None),  # 20
        (-283.84757, 5.582, (1.89999, 20)),
        (-35.75726, 0.97, (1.83265, 43.91)),
        (152.1026, 4.288, None),
        (-31.7122, 0.96, (1.85744, 42.26)),
        (-150.50637, d25, None),  # 25
        (0.0, 2.243, None),  # 26: stop
        (-192.64537, 5.665, (1.60937, 63.17)),
        (-43.73759, 0.12, None),
        (203.51567, 8.733, (1.4477, 92.85)),
        (-56.23642, 3.102, None),  # 30
        (170.21327, 6.139, (1.82474, 46.45)),
        (-139.98158, 2.709, None),
        (117.64258, 6.904, (1.497, 81.54)),
        (-55.41364, 1.35, (1.86901, 24.14)),
        (28474.09453, 6.478, None),  # 35
        (-78.70364, 1.19, (1.883, 40.76)),
        (-127.31523, 42.018, None),
        (83.01507, 4.069, (1.816, 46.62)),
        (-114.29567, 1.738, None),
        (64.91417, 3.66, (1.9, 21.27)),  # 40
        (-190.45785, 1.06, (1.883, 40.76)),
        (21.3555, 1.326, None),
        (22.29736, 10.16, (1.48749, 70.24)),
        (-23.39602, 1.446, (1.883, 40.76)),
        (99.26713, 0.357, None),  # 45
        (75.62039, 10.021, (1.48749, 70.24)),
        (-27.8366, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 18.977, None),  # 50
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
