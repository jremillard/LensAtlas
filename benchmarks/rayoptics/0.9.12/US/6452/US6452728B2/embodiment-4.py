"""Wide projection lens with a long space behind it, 11.8 mm, F/3, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (32.79982, 3.5020967e-05, -8.659474e-08, 1.2542213e-10, -6.6214841e-14, -1.0583201e-17, 2.1834647e-20),
    2: (-3.143952, 3.8128909e-05, -1.3036009e-07, 2.3490044e-10, -1.595244e-13, -2.3343029e-18, 3.3386459e-20),
    21: (5.656857, 5.7780988e-08, 5.0172158e-09, 5.67066e-12, 1.4116746e-14, 0.0, 0.0),
    22: (-96.65446, 1.8810461e-06, -1.372124e-07, -1.4116834e-10, 2.6262719e-12, -9.9308871e-15, 1.4447615e-17),
    23: (-2.165457, 3.4512883e-06, -3.2416442e-08, -4.9537585e-10, 3.3877491e-12, -9.6148395e-15, 1.1066089e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-523.6556, 4.0, 1.491),  # 1
    (514.0728, 0.3106203, None),
    (32.11425, 4.897889, 1.8155),
    (18.13915, 9.891571, None),
    (615.953, 1.867131, 1.5168),  # 5
    (38.07008, 4.872353, None),
    (-55.8922, 10.76093, 1.9525),
    (-158.9936, 33.43624, None),
    (27.15409, 1.71539, 1.84666),
    (65.88343, 1.703782, 1.835),  # 10
    (389.4769, 1.885492, None),
    (0.0, 10.1411, None),
    (-34.59501, 7.346158, 1.43425),
    (-20.98952, 1.303026, None),
    (-16.54598, 1.698124, 1.80645),  # 15
    (16.54598, 5.182819, 1.784696),
    (173.9901, 0.2414552, None),
    (35.77961, 8.228911, 1.455999),
    (-29.56398, 0.734205, None),
    (38.65487, 5.236639, 1.5168),  # 20
    (-96.22279, 0.312764, None),
    (83.18422, 3.34, 1.491),
    (-137.8496, 5.03, None),
    (0.0, 26.0, 1.5168),
    (0.0, 3.0, None),  # 25
    (0.0, 2.74, 1.471693),
    (0.0, 1.552387, None),  # 27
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
