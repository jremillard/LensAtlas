"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d21, d23, d27
    1: (15.7224, 0.5813, 3.5781, 7.3623, 1.246, 0.497589),
    2: (7.0198, 10.1911, 2.6708, 4.1109, 4.4974, 0.497484),
    3: (0.6203, 18.2614, 1.0, 0.8, 7.8083, 0.496862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -6.0052e-05, -5.8498e-07, 4.9028e-09, -4.2864e-11),
    19: (0.0, 0.0010793, 5.4093e-05, -1.7859e-06, 3.5533e-07),
    24: (0.0, -0.0059892, 0.0012134, -7.4232e-05, 1.4475e-06),
    25: (0.0, -0.010626, 0.0021606, -0.00013377, 2.6619e-06),
}  # fmt: skip


def rows(d7, d12, d15, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (70.982, 0.7, 1.85135),  # 1
        (11.768, 3.9, None),
        (0.0, 15.4, 1.90366),
        (0.0, 0.1, None),
        (23.326, 2.13, 1.92286),  # 5
        (-117.343, 0.6, 1.71736),
        (16.15, d7, None),
        (20.673, 2.56, 1.62299),
        (-13.212, 0.6, 1.84666),
        (-52.878, 0.1, None),  # 10
        (22.525, 1.56, 1.72916),
        (-67.109, d12, None),
        (-12.096, 0.6, 1.7433),
        (4.474, 1.2, 1.92286),
        (7.56, d15, None),  # 15
        (0.0, 0.5, None),
        (4.847, 6.0, 1.497),
        (-4.516, 0.4, 1.81474),
        (-24.761, 0.1, None),
        (13.489, 1.66, 1.58913),  # 20
        (-12.367, d21, None),
        (-12.497, 0.4, 1.713),
        (14.547, d23, None),
        (-54.952, 1.5, 1.607),
        (-9.727, 0.5, None),  # 25
        (0.0, 0.5, 1.5168),
        (0.0, d27, None),  # 27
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
