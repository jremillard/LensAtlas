"""Zoom lens, 6 elements, not given mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (1.5748, 0.6651, 0.8051),
    2: (0.1, 1.606, 1.3391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (39.0062, -0.0040574, -0.0015071, -0.000114035, 9.22284e-06),
    7: (-17.1964, -0.0197602, -0.122007, 0.0630003, -0.0458731),
    8: (-0.1246, -0.0669706, -0.0612734, 0.0353452, -0.00916573),
    9: (-10.0, 0.00367969, 0.00951233, -0.00195842, 0.000169337),
    10: (-10.0, -0.00679528, 0.0043088, -0.000783427, 0.000117297),
}  # fmt: skip


def rows(d2, d8, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-4.4515, 0.6, 1.525),  # 1
        (11.0505, d2, None),
        (2.0, 1.1118, 1.804),
        (-5.2023, 0.1, None),
        (-3.2432, 0.742, 1.805),  # 5
        (-17.5112, 0.3391, None),
        (2.9675, 0.6072, 1.607),
        (1.5177, d8, None),
        (-9.0822, 0.8, 1.525),
        (-50.9269, d10, None),  # 10
        (26.559, 1.3548, 1.805),
        (-8.2526, 0.3, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
