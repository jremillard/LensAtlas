"""Zoom lens, 7 elements, 8.25 to 23.4 mm, f/2.88 to 5.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (17.34, 7.22, 0.5, 3.23807),
    2: (7.51, 13.99, 0.57, 3.234232),
    3: (1.71, 25.5, 0.64, 3.224627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.73983, 9.4365e-06, 9.9024e-07, -2.7669e-08, 2.8153e-10),
    6: (-0.207546, -2.2812e-05, 2.5032e-07, -2.2068e-08, 5.4685e-10),
    12: (-863.78, 0.00047474, 1.2905e-06, 9.5112e-07, -3.7423e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (352.892, 1.1, 1.7725),  # 1
        (7.759, 4.07, None),
        (15.041, 2.0, 1.84666),
        (31.135, d4, None),
        (0.0, 1.4, None),  # 5
        (10.501, 3.54, 1.8061),
        (-153.442, 0.2, None),
        (13.935, 1.79, 1.7432),
        (-16.479, 1.12, 1.80518),
        (9.574, 1.32, None),  # 10
        (-87.968, 3.03, 1.69895),
        (214.039, d12, None),
        (27.534, 2.0, 1.72916),
        (-46.977, d14, None),
        (0.0, 2.97, 1.51633),  # 15
        (0.0, d16, None),  # 16
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group1"] = focal_length(build(table[0:4], first=1))
out["f_group2"] = focal_length(build(table[5:12], first=6))
out["f_group3"] = focal_length(build(table[12:14], first=13))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
