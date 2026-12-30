"""Zoom lens, 6 elements, 28 to 70 mm, f/4.6 to 7.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12
    1: (29.574, 34.3),
    2: (13.056, 47.0),
    3: (2.638, 67.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.364, 2.234e-06, 1.5985e-08, -8.9313e-11, 0.0),
    6: (0.0, -2.5333e-06, 2.8475e-08, -1.114e-09, 1.4457e-11),
    11: (-0.0011, -0.0003482, -2.5868e-06, 5.1062e-09, 0.0),
    12: (0.0, -0.00021561, -1.392e-06, 1.8243e-08, 0.0),
}  # fmt: skip


def rows(d4, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (67.754, 1.8, 1.79952),  # 1
        (14.17, 6.0, None),
        (20.722, 4.0, 1.84666),
        (32.608, d4, None),
        (0.0, 1.0, None),  # 5
        (14.824, 5.47, 1.58913),
        (-21.336, 1.5, 1.74077),
        (-110.555, 7.23, None),
        (-51.819, 1.8, 1.6968),
        (-239.289, 2.56, None),  # 10
        (-34.054, 1.8, 1.49241),
        (-40.21, d12, None),  # 12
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
