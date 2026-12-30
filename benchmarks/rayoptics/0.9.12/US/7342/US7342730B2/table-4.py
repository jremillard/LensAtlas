"""Zoom lens, 12 elements, 4.16 to 32.01 mm, f/2.87 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3, d11, d19, d21, d23, d25
    1: (1.5, 16.759, 1.0, 3.033, 2.577, 1.099768),
    2: (15.267, 5.723, 3.462, 8.103, 4.181, 1.101303),
    3: (31.226, 1.0, 1.0, 17.236, 4.413, 1.106475),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, -5.86877e-05, -5.58973e-07, 3.104e-08, -4.0968e-10),
    13: (-1.0, -0.000127419, 8.92175e-07, -2.08332e-07, -2.51431e-09),
    14: (-1.0, -0.000125741, 2.0324e-06, -3.92871e-07, 4.80844e-09),
    21: (-1.0, 2.34097e-05, 1.65895e-06, -1.88728e-07, 5.56194e-09),
}  # fmt: skip


def rows(d3, d11, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (33.532, 1.0, 1.84666),  # 1
        (20.576, 6.84, 1.70154),
        (193.315, d3, None),
        (40.609, 0.9, 1.883),
        (8.45, 2.89, None),  # 5
        (239.555, 1.0, 1.805),
        (7.171, 1.58, None),
        (12.764, 2.96, 1.84666),
        (-25.516, 0.57, None),
        (-14.295, 0.8, 1.7725),  # 10
        (-1129.831, d11, None),
        (0.0, 0.5, None),
        (8.612, 2.58, 1.58913),
        (-59.694, 0.1, None),
        (11.938, 3.23, 1.497),  # 15
        (28.61, 1.0, 1.84666),
        (6.726, 0.83, None),
        (46.366, 1.83, 1.48749),
        (-20.554, d19, None),
        (11.19, 2.25, 1.48749),  # 20
        (189.108, d21, None),
        (9.698, 1.95, 1.51503),
        (17.552, d23, None),
        (0.0, 1.22, 1.5168),
        (0.0, d25, None),  # 25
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
