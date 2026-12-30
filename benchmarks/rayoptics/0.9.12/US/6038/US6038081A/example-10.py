"""Video camera zoom lens, 11 elements, 4.28 to 49.47 mm, f/1.66 to 2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d19
    1: (0.6, 25.37, 7.2, 8.05, 2.000271),
    2: (14.77, 11.2, 3.38, 11.87, 2.006223),
    3: (23.15, 2.82, 4.06, 11.19, 1.99888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (21.446, 3.9474e-06, -1.5286e-08, 2.0471e-10, -7.5663e-13, 1.1535e-15),
    3: (31.485, 9.6554e-06, -1.1505e-08, 2.2193e-10, -6.8565e-13, 7.6788e-16),
    8: (-0.83685, 0.00023197, 6.2076e-06, -4.301e-06, 3.863e-07, -1.1971e-08),
    10: (-0.068456, 6.5563e-05, -4.4002e-06, -1.4531e-07, 5.5504e-09, 0.0),
    11: (-0.10284, -0.0005397, 5.055e-05, -2.5447e-06, 6.4902e-08, -6.5785e-10),
    12: (-0.2437, -0.0005609, 5.7383e-05, -2.778e-06, 6.8124e-08, -6.6989e-10),
    13: (-0.054375, -0.00012796, 2.0024e-05, -1.0117e-06, 2.2356e-08, -1.9562e-10),
    15: (-4.1732, 0.00058809, 8.5151e-06, -9.8369e-07, 3.2033e-08, -3.8912e-10),
}  # fmt: skip


def rows(d5, d10, d12, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (130.398, 6.9, 1.5247),  # 1
        (-29.159, 2.0, 1.583),
        (1342.071, 0.2, None),
        (24.371, 4.5, 1.60311),
        (-423.607, d5, None),  # 5
        (72.533, 0.55, 1.713),
        (5.337, 3.35, None),
        (-8.268, 1.65, 1.497),
        (8.603, 2.7, 1.583),
        (-28.81, d10, None),  # 10
        (20.448, 2.5, 1.497),
        (-41.618, d12, None),
        (17.32, 3.4, 1.497),
        (-17.714, 2.1, 1.583),
        (9.942, 0.3, None),  # 15
        (10.897, 4.1, 1.58913),
        (-16.975, d17, None),
        (0.0, 4.48, 1.51633),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
