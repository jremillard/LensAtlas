"""Zoom lens, 2 elements, 2.8 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7
    1: (0.72,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.066977, -0.0430707, 0.0751205, -0.040747),
    2: (0.0, 0.141687, -0.210835, 0.529713, -0.750323),
    4: (0.0, -0.246256, 0.927029, -6.41748, 10.7157),
    5: (0.0, 0.0298176, -0.0602561, 0.37781, -0.494721),
}  # fmt: skip


def rows(d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (4.014, 0.7, 1.8061),  # 1
        (6.875, 0.26, None),
        (0.0, 0.18, None),
        (-1.644, 1.07, 1.58913),
        (-1.05, 0.63, None),  # 5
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
