"""Zoom viewfinder of a camera. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (11.269, 0.933, 11.523),
    2: (5.127, 10.686, 7.911),
    3: (0.8, 20.118, 2.807),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-4.123, 0.00013895, -4.666e-06, 1.3285e-07, -1.185e-09),
    5: (0.0, -0.00024951, 5.7378e-06, -1.1119e-07, 3.9585e-10),
    10: (0.0, -8.2408e-05, 3.4134e-08, -4.2531e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (68.4137, 1.4248, 1.49216),  # 1
        (16.4468, d2, None),
        (15.1289, 3.8, 1.49216),
        (-17.1758, d4, None),
        (28.3303, 3.0, 1.49216),  # 5
        (-33.3135, d6, None),
        (0.0, 8.0, None),
        (37.0672, 34.0321, 1.49216),
        (-19.7062, 0.2101, None),
        (7.8399, 2.3824, 1.49216),  # 10
        (7.9014, 15.02, None),
        (0.0, 0.0, None),  # 12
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
out["fii"] = focal_length(build(table[7:11], first=8))
out["fi_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
out["fi_3"] = focal_length(build(table[0:6], first=1))
print(json.dumps(out))
