"""Zoom viewfinder, angular magnification 0.54 to 1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (5.5728, 3.2519, 2.227),
    2: (2.8171, 3.3726, 4.862),
    3: (0.6097, 0.6877, 9.7544),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.2005, 0.0014709, -6.401e-05, -1.4982e-06, 2.3589e-07),
    3: (0.8422, -0.00095843, 1.9336e-05, -7.4622e-06, 4.2967e-07),
    6: (-5.933, 0.00016247, 4.8657e-06, -7.2456e-07, 5.3749e-08),
    7: (22.2054, 1.9462e-06, 4.3832e-05, -7.2081e-06, 5.7698e-07),
    12: (1.0359, -0.00021363, 5.2949e-07, -1.7094e-08, 3.2416e-11),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-11.943, 0.6788, 1.58423),  # 1
        (7.9898, d2, None),
        (7.0023, 1.9363, 1.49241),
        (-26.3204, d4, None),
        (11.0355, 1.7332, 1.49241),  # 5
        (-14.7799, d6, None),
        (-17.811, 13.0, 1.52542),
        (0.0, 1.5, None),
        (0.0, 0.0, None),
        (12.694, 22.3073, 1.52542),  # 10
        (0.0, 0.5, None),
        (13.947, 2.9864, 1.52542),
        (-19.8673, 17.9203, None),
        (0.0, 0.0, None),  # 14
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
out["fr"] = focal_length(build(table[11:13], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
