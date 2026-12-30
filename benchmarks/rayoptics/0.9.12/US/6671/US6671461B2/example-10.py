"""Zoom viewfinder with a picture inside, 7 elements, 0.686 to 2.019 times. RayOptics 0.9.12.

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
    1: (25.8585, 1.0, 3.2733),
    2: (12.8666, 9.331, 5.0026),
    3: (7.9, 20.305, 1.7063),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.3019, -0.000103082, 1.18309e-06, -3.69689e-09),
    3: (-0.1784, -0.000131901, 1.62576e-07, -5.25998e-10),
    6: (-0.076, -7.29856e-05, -1.57784e-06, 2.8595e-08),
    8: (0.194, 3.47928e-05, 5.46298e-08, 1.4014e-09),
    12: (0.0, -0.000229965, -5.49255e-06, 0.0),
    15: (0.0, 0.000123613, 7.32239e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-35.4073, 1.3547, 1.58423),  # 1
        (15.7324, d2, None),
        (14.1173, 4.2036, 1.49241),
        (-19.7136, d4, None),
        (-21.3268, 1.0, 1.58423),  # 5
        (15.4585, d6, None),
        (47.9547, 14.7087, 1.52542),
        (-16.9222, 0.5, None),
        (40.5011, 39.7256, 1.52542),
        (-22.467, 4.0295, None),  # 10
        (0.0, 7.6484, None),
        (-6.8411, 3.0616, 1.58423),
        (-9.5101, 1.9354, None),
        (16.4813, 5.2395, 1.497),
        (-12.4181, 15.7651, None),  # 15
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
