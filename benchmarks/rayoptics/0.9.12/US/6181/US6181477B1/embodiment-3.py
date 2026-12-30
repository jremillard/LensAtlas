"""Zoom lens, 2 elements, 2.5 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

POSITIONS = {  # d7
    1: (0.73,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0852011, -0.033857, 0.0329758, -0.006429),
    2: (0.0, 0.200909, -0.169322, 0.445012, -0.150427),
    4: (0.0, -0.127562, 0.318856, -2.00083, 2.86738),
    5: (0.0, 0.0132522, 0.0373996, -0.0765258, 0.0576368),
}  # fmt: skip


def rows(d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (6.14, 0.7, 1.8061),  # 1
        (4.722, 0.33, None),
        (0.0, 0.46, None),
        (-2.695, 1.08, 1.713),
        (-1.2, 0.62, None),  # 5
        (0.0, 2.34, 1.5168),
        (0.0, d7, None),  # 7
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_2"] = focal_length(build(table[3:5], first=4))
print(json.dumps(out))
