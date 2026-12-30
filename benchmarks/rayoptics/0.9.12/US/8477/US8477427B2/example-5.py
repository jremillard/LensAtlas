"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.45 to 6.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (21.29573, 14.64685, 0.50004),
    2: (8.5808, 22.09392, 0.500127),
    3: (1.00965, 34.76978, 0.500363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6143, 1.0757e-05, 6.9971e-07, -8.7059e-09, 5.4631e-11),
    15: (-3.7879, 0.00013194, 8.9518e-07, 1.9802e-07, -7.9333e-09),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (46.1233, 1.0, 1.8061),  # 1
        (8.7561, 5.5, None),
        (82.6489, 1.0, 1.6968),
        (24.5803, 2.7127, None),
        (21.5657, 2.2, 1.84666),  # 5
        (67.1646, d6, None),
        (16.5245, 1.55, 1.816),
        (-1644.54, 1.0, None),
        (0.0, 1.0, None),
        (13.4354, 2.0, 1.497),  # 10
        (-32.6173, 5.0, 2.0033),
        (-11300.0, 1.0, None),
        (405.87, 1.0, 1.883),
        (7.7525, 3.8, 1.497),
        (-26.2988, d15, None),  # 15
        (0.0, 3.07, 1.5168),
        (0.0, d17, None),  # 17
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
