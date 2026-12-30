"""Zoom lens, 10 elements, 9.8 to 27.6 mm, f/3.63 to 6.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (20.25218, 6.13977, 4.000239),
    2: (8.32372, 12.62652, 4.000425),
    3: (1.13626, 23.63435, 4.000888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-155.3886, 4.4581e-05, 5.19e-06, 1.2297e-08, -2.6833e-09),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (115.9747, 2.0, 1.64),  # 1
        (-68.982, 0.1, None),
        (100.0798, 1.0, 1.835),
        (8.8788, 3.2, None),
        (-99.6193, 1.0, 1.5168),  # 5
        (26.1734, 0.6, None),
        (14.2994, 2.0, 1.84666),
        (36.0022, d8, None),
        (0.0, 0.5, None),
        (13.4448, 1.594, 1.6968),  # 10
        (59.947, 1.0, None),
        (12.9107, 2.0, 1.603),
        (-106.208, 1.0, 1.90366),
        (21.0886, 3.7407, None),
        (21.1966, 3.0, 1.49782),  # 15
        (-14.8929, 1.0, 1.8061),
        (-51.6483, d17, None),
        (3781.778, 2.6, 1.48749),
        (-55.1517, 2.1874, None),
        (0.0, 3.26, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
