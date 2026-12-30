"""Camera lens, 12 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d21
    1: (1e10, 16.22, 149.650046),
    2: (972.732525, 5.01, 160.856185),
}

ASPHERES = {  # surface: K, A4
    14: (0.0, -8.22e-07),
}  # fmt: skip


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (1158.002, 13.04, 1.6968),  # 1
        (-12118.576, 0.41, None),
        (284.413, 7.13, 1.8061),
        (88.912, 29.75, None),
        (679.762, 13.51, 1.7495),  # 5
        (-679.762, d6, None),
        (272.15, 5.3, 1.6968),
        (85.614, 28.32, None),
        (146.287, 40.75, 1.80518),
        (-529.806, 10.19, None),  # 10
        (-639.188, 10.19, 1.69895),
        (72.738, 35.32, 1.8061),
        (-115.808, 11.7, None),
        (-111.446, 0.41, 1.52),
        (-111.446, 8.15, 1.78472),  # 15
        (214.278, 12.91, None),
        (-267.373, 6.11, 1.80518),
        (433.485, 24.32, 1.7725),
        (-111.879, 0.41, None),
        (-268.509, 19.0, 1.6968),  # 20
        (-100.159, d21, None),  # 21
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
