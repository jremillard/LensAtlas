"""Zoom lens made on two glass wafers, 2.15 to 4.29 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.11  # no value depends on it

POSITIONS = {  # d4, d8
    1: (0.044505, 3.955),
    2: (1.401871, 2.591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.04914, 0.5497, -4.522, 14.91, -21.85, 11.94),
    4: (0.0, -0.1225, 1.44, -12.51, 50.96, -95.96, 68.3),
    5: (0.0, -0.08855, 2.33, -14.67, 45.57, -51.41, 0.0),
    8: (0.0, 0.4078, -2.986, 36.19, -168.3, 295.6, 0.0),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-2.587398, 0.02, 1.481),  # 1
        (0.0, 0.4, 1.525),
        (0.0, 0.02, 1.481),
        (3.530633, d4, None),
        (1.027796, 0.193778, 1.481),  # 5
        (0.0, 0.4, 1.525),
        (0.0, 0.07304748, 1.481),
        (-7.719257, d8, None),
        (0.0, 0.4, 1.525),
        (0.0, 0.04, None),  # 10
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
out["image"] = focus(lens)
out["ftele"] = None  # this program cannot calculate it
out["fwide"] = None  # this program cannot calculate it
print(json.dumps(out))
