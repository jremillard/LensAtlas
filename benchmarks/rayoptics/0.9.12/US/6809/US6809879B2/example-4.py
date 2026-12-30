"""Zoom lens, 7 elements, 4.52183 to 12.89068 mm, f/2.6711 to 4.4763. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.91311, 2.53628, 0.92173),
    2: (4.64116, 7.96154, 0.73097),
    3: (1.5, 12.89132, 0.98383),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00068299, 1.0852e-05, -1.9749e-06),
    6: (0.0, -0.0011584, 5.8468e-05, -1.5685e-05),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (53.898, 0.7, 1.7432),  # 1
        (5.0423, 2.0, None),
        (7.8354, 1.8, 1.84666),
        (11.9718, d4, None),
        (0.0, 1.2, None),  # 5
        (3.6614, 2.0, 1.7432),
        (10.0, 0.7, 1.76182),
        (3.0042, 0.4, None),
        (9.1592, 0.7, 1.59551),
        (5.0, 1.3, 1.7725),  # 10
        (-117.273, d11, None),
        (15.9517, 1.8, 1.48749),
        (-17.8228, d13, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2107, None),  # 18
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
