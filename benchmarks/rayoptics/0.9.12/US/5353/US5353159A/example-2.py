"""Zoom lens, 8 elements, 36.2 to 67.55 mm, f/4.52 to 7.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d16
    1: (3.5, 10.159, 6.999165),
    2: (7.289, 6.37, 17.108392),
    3: (10.251, 3.407, 30.692986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.7746e-05, 4.2452e-08, 5.5561e-10, -1.5989e-11),
}  # fmt: skip


def rows(d3, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (13.664, 2.5185, 1.80518),  # 1
        (10.1341, 3.0742, 1.48749),
        (21.3556, d3, None),
        (0.0, 1.8, None),
        (-9.2733, 1.0463, 1.58904),  # 5
        (-17.9885, 1.785, None),
        (351.4614, 3.131, 1.48749),
        (-12.1155, 0.2, None),
        (42.799, 2.0333, 1.56384),
        (-75.2257, d10, None),  # 10
        (-17.8272, 2.2, 1.65016),
        (-14.679, 0.2, None),
        (-30.6024, 1.4, 1.757),
        (-317.2613, 3.5, None),
        (-18.7554, 1.7, 1.713),  # 15
        (-83.4094, d16, None),  # 16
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
