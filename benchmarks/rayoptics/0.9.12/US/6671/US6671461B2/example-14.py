"""Zoom viewfinder with a picture inside, 7 elements, 0.53 to 2.054 times. RayOptics 0.9.12.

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
    1: (12.0419, 1.1332, 7.8982),
    2: (7.5075, 8.3326, 5.2332),
    3: (3.7196, 16.3538, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2943, -9.84819e-06, -2.39182e-08, 4.94427e-10),
    3: (-0.2438, -0.000113792, -6.83279e-08, -6.63089e-09),
    4: (-0.0218, 6.76356e-05, -1.1979e-07, -2.64472e-09),
    6: (-0.0422, -0.000528848, 2.13243e-06, 1.98353e-08),
    8: (0.1608, 0.000186541, 1.81579e-07, 3.74182e-08),
    9: (0.0115, -3.79724e-05, -6.23075e-07, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    14: (0.0, 1.76029e-05, 3.42514e-07, 0.0),
    15: (0.0, 6.14363e-05, 4.37825e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (82.9717, 1.0, 1.58425),  # 1
        (10.0913, d2, None),
        (10.3969, 4.2911, 1.52542),
        (-21.6082, d4, None),
        (-11.43, 1.0, 1.58425),  # 5
        (9.3984, d6, None),
        (11.1076, 9.9, 1.52542),
        (-24.3057, 0.5, None),
        (15.7603, 22.4265, 1.52542),
        (0.0, 2.2691, None),  # 10
        (0.0, 2.55, None),
        (15.9134, 15.5881, 1.52542),
        (-39.1, 1.7582, None),
        (25.7997, 5.1865, 1.52542),
        (-16.7689, 16.8782, None),  # 15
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
