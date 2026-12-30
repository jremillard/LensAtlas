"""Zoom lens, 8 elements, 5.42 to 10.3 mm, f/2.9 to 3.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d13, d15, d17
    1: (11.583, 2.798, 1.1918, 1.298873),
    2: (6.5829, 4.8643, 1.3266, 1.297254),
    3: (1.9438, 6.9381, 2.1946, 1.293909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-2.812, 0.00073961, 0.00063091, -0.00041788, 6.9553e-05),
    8: (-2.812, 0.00073961, 0.00063091, -0.00041788, 6.9553e-05),
}  # fmt: skip


def rows(d5, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.278, 1.0, 1.883),  # 1
        (9.336, 1.96, None),
        (-396.301, 0.6, 1.516),
        (7.975, 1.6, 1.847),
        (15.834, d5, None),  # 5
        (0.0, 0.5, None),
        (5.137, 1.22, 1.806),
        (-22.737, 0.2, None),
        (10.276, 1.1, 1.773),
        (-32.327, 0.8, 1.847),  # 10
        (3.166, 0.95, None),
        (-4.736, 1.0, 1.816),
        (-4.48, d13, None),
        (33.559, 1.5, 1.729),
        (-9.983, d15, None),  # 15
        (0.0, 2.7, 1.516),
        (0.0, d17, None),  # 17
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
out["f_group1"] = focal_length(build(table[0:5], first=1))
out["f_group2"] = focal_length(build(table[6:13], first=7))
out["f_group3"] = focal_length(build(table[13:15], first=14))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
