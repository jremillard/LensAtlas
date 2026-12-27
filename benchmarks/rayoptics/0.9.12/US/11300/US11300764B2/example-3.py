"""US11300764B2/example-3: zoom lens, 16 elements, 16.489 to 77.714 mm, f/4.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d21, d24
    1: (16.489, 4.13, 0.8, 17.932, 2.496, 5.645),
    2: (36.516, 4.13, 12.911, 7.217, 3.982, 20.11),
    3: (77.714, 4.13, 31.637, 2.961, 3.292, 33.038),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (0.0, -1.7395978e-05, 2.4371987e-06, 1.0344411e-07, -1.2677658e-08, -1.320907e-10, 2.7741079e-11, -3.0574453e-13),
    7: (0.0, -5.3566161e-05, 3.5906409e-06, 3.6976701e-08, -4.6667222e-08, 2.567002e-09, 4.6681502e-10, -3.5875113e-11),
    15: (0.0, -2.7226806e-05, 6.4928718e-06, -1.6697118e-06, 1.4480647e-07, 4.5420622e-09, -1.3619176e-09, 4.0475784e-11),
    16: (0.0, 1.0020418e-06, 7.3657138e-06, -2.0833633e-06, 2.0462468e-07, 5.101296e-09, -2.251336e-09, 9.4398056e-11),
    20: (0.0, -3.0824782e-05, -1.5396547e-05, 8.9851464e-06, -2.603994e-06, 3.9904814e-07, -3.1272708e-08, 9.4962207e-10),
    21: (0.0, 3.9383615e-05, -1.2125492e-05, 6.7627679e-06, -1.8805572e-06, 2.7760299e-07, -2.1241901e-08, 6.2918187e-10),
    25: (0.0, 1.8948283e-05, 2.1106325e-06, -7.6404143e-08, 1.2442486e-08, -1.2366207e-09, -5.960505e-11, 7.8724492e-12),
    26: (0.0, 4.9627909e-05, -3.1509149e-06, 2.0026483e-07, 3.8679839e-08, -3.9954683e-09, -7.8251033e-11, 1.3297708e-11),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (127.23794, 1.5, (1.95906, 17.47)),  # 1
        (68.36118, 5.188, (1.883, 40.76)),
        (353.42458, 0.15, None),
        (51.0506, 5.536, (1.61014, 60.76)),
        (176.82084, d5, None),  # 5
        (197.6708, 1.5, (1.83268, 39.67)),
        (12.65278, 8.03, None),
        (-16.65132, 0.7, (1.70054, 56.2)),
        (-64.65678, 0.526, None),
        (88.26127, 3.078, (1.94595, 17.98)),  # 10
        (-40.30466, 1.695, None),
        (-18.46617, 0.7, (1.79664, 25.42)),
        (-29.44876, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (19.22635, 6.0, (1.68948, 31.02)),  # 15
        (-52.94274, 1.415, None),
        (66.22177, 0.6, (1.84693, 22.65)),
        (11.65503, 5.166, (1.51822, 64.3)),
        (47.46314, 1.6, None),
        (17.59201, 6.0, (1.4139, 100.82)),  # 20
        (-21.14694, d21, None),
        (61.7312, 2.0, (1.95906, 17.47)),
        (-178.94136, 0.61, (1.8044, 39.59)),
        (16.6101, d24, None),
        (202.68635, 4.726, (1.58313, 59.38)),  # 25
        (-31.31369, 0.877, None),
        (-104.68838, 1.5, (1.85883, 30)),
        (32.17344, 4.796, (1.59827, 46.77)),
        (-259.27698, 9.888, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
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
