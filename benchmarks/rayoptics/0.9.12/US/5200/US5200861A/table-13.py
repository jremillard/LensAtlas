"""Wide-angle projection lens with even light, 48.6 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1026.931  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1652e-06, 1.6477e-07, -1.1785e-09, 4.6238e-12, -8.9805e-15, 7.24e-18),
    2: (0.0, -3.1867e-06, 2.2815e-07, -3.698e-09, 3.0597e-11, -1.2642e-13, 2.1285e-16),
    4: (0.0, 1.0187e-05, -5.59e-07, 7.0504e-09, -5.6198e-11, 2.265e-13, -3.6485e-16),
    5: (0.0, -1.459e-06, -6.5322e-08, 3.9611e-10, -1.7857e-12, 3.6369e-15, -6.0169e-19),
    13: (0.0, -3.2759e-06, 4.1121e-10, -4.1352e-13, 2.6198e-16, -8.4179e-20, 1.7419e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.9168, 5.5, 1.49378),  # 1
    (15.6657, 20.43, None),
    (0.0, 11.1508, None),
    (-18.4427, 5.5, 1.49378),
    (-22.17, 0.2, None),  # 5
    (-4383.696, 13.0, 1.51872),
    (-30.4903, 16.1968, None),
    (366.0689, 27.0, 1.51872),
    (-39.5008, 3.5, 1.81264),
    (-417.097, 0.2, None),  # 10
    (60.7265, 11.0, 1.51872),
    (103.6803, 3.5, None),
    (77.5843, 10.0, 1.49378),
    (-500.0, 37.9922, None),
    (0.0, 7.5, 1.52458),  # 15
    (0.0, 0.0062, None),  # 16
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
