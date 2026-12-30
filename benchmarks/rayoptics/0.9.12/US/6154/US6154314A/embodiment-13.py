"""Zoom viewfinder, angular magnification 0.5 to 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (4.562, 0.6),
    2: (2.345, 3.406),
    3: (1.274, 5.868),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0052, -0.00061645, 8.746e-05, -6.5747e-06, 5.2712e-07),
    4: (0.0212, 0.0014315, 9.0858e-05, -9.3088e-06, 1.3704e-06),
    5: (-0.0079, -0.00028448, -3.8411e-05, 8.5221e-06, -7.0129e-07),
    6: (0.1306, 0.00012329, -0.00011992, 3.4533e-05, -2.6934e-06),
    12: (-2.3828, -5.7708e-05, 1.0196e-06, -1.6073e-08, -3.085e-11),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-7.0651, 1.0006, 1.58423),  # 1
        (18.2161, d2, None),
        (5.3244, 3.3465, 1.52542),
        (-9.3855, d4, None),
        (10.3934, 1.6456, 1.58423),  # 5
        (9.3913, 0.9923, None),
        (0.0, 10.7761, 1.52542),
        (0.0, 1.5125, None),
        (0.0, -0.1, None),
        (8.9577, 20.2534, 1.52542),  # 10
        (0.0, 1.2903, None),
        (14.24, 2.7946, 1.49241),
        (-15.6165, 15.9201, None),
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
