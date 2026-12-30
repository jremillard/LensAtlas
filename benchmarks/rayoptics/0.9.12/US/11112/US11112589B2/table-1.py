"""Miniature camera lens, 4 elements, 2.7 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3375, 0.0054245, -0.10041, 1.2427, -5.8561, 12.857, -13.611, 5.3755),
    2: (40.2114, -0.062944, 0.020953, -1.661, 9.0631, -25.445, 34.154, -18.264),
    4: (90.7449, -0.15221, -0.74008, 1.6603, -5.4391, 14.329, -26.241, 20.37),
    5: (-66.3022, -0.030623, -0.21759, -2.0148, 8.9557, -17.477, 16.545, -5.901),
    6: (-0.8436, 0.7213, -2.0229, 3.3343, -3.9645, 5.6109, -5.105, 1.7554),
    7: (-2.7512, -0.13583, -0.91099, 4.0056, -9.5078, 12.635, -8.2627, 2.0973),
    8: (-1.3795, -0.46117, 0.46443, -0.38262, 0.22156, -0.081472, 0.016596, -0.001396),
    9: (-6.0289, -0.10127, 0.022482, 0.011127, -0.017628, 0.0089352, -0.0022018, 0.00021299),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4684, 0.4413, 1.53),  # 1
    (5.2459, 0.0706, None),
    (0.0, 0.4499, None),
    (-7.909, 0.235, 1.53),
    (-8.0, 0.2257, None),  # 5
    (-0.8016, 0.4164, 1.62),
    (-0.7398, 0.035, None),
    (1.1271, 0.3895, 1.62),
    (0.863, 0.6101, None),
    (0.0, 0.61, 1.52),  # 10
    (0.0, 0.41125, None),  # 11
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
