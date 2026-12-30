"""Zoom viewfinder with a picture inside, 7 elements, 0.692 to 2.018 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (25.7084, 1.0, 2.8644),
    2: (12.8854, 9.0863, 5.0585),
    3: (7.7602, 19.865, 1.4948),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3019, -0.000108535, 1.48477e-06, -7.3706e-09),
    3: (-0.1784, -0.000138562, 1.91486e-07, -9.59282e-10),
    6: (-0.076, -4.7045e-05, -2.115e-06, 3.61544e-08),
    8: (0.193, 4.06798e-05, -8.51164e-08, 3.41981e-09),
    12: (0.0, -0.000497284, -5.19125e-06, 0.0),
    14: (0.0, 0.000111128, -2.84749e-06, 0.0),
    15: (0.0, 0.000170029, -6.56818e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-37.0118, 1.6264, 1.58423),  # 1
        (15.0266, d2, None),
        (13.6624, 4.2776, 1.49241),
        (-19.735, d4, None),
        (-23.9768, 0.68, 1.58423),  # 5
        (15.4052, d6, None),
        (64.0979, 14.4273, 1.52542),
        (-16.0524, 0.5, None),
        (46.4363, 39.5267, 1.52542),
        (-21.012, 3.7943, None),  # 10
        (0.0, 6.9095, None),
        (-9.9877, 3.6912, 1.58423),
        (-15.7572, 0.9421, None),
        (19.1293, 7.8836, 1.52542),
        (-10.9574, 15.7651, None),  # 15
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
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
