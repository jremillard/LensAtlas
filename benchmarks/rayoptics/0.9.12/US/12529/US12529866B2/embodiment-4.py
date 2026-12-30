"""Zoom lens, 21 elements, 19 to 90 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.95  # no value depends on it

POSITIONS = {  # d15, d22, d23, d25, d30
    1: (0.96, 30.43, 9.15, 24.43, 1.76),
    2: (19.15, 12.24, 11.95, 13.27, 10.13),
    3: (29.68, 1.7, 1.71, 2.02, 31.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.63182, 8.41422e-08, 4.0532e-11, -6.76543e-13),
    16: (0.0, 2.77839e-07, -1.12528e-09, -1.24698e-12),
    25: (0.0, 6.24439e-06, 6.92935e-10, 1.01985e-12),
}  # fmt: skip


def rows(d15, d22, d23, d25, d30):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (104.521, 2.7, 1.7725),  # 1
        (30.315, 14.58, None),
        (-63.571, 1.98, 1.7725),
        (199.025, 3.89, None),
        (74.494, 3.29, 1.89286),  # 5
        (115.023, 2.02, None),
        (116.955, 7.83, 1.62041),
        (-78.664, 0.2, None),
        (81.511, 1.89, 1.85478),
        (36.329, 6.64, 1.497),  # 10
        (331.011, 3.24, None),
        (115.367, 4.63, 1.59522),
        (-164.145, 0.18, None),
        (63.769, 4.6, 1.76385),
        (875.792, d15, None),  # 15
        (184.662, 1.26, 1.883),
        (25.638, 3.57, None),
        (-158.203, 1.08, 1.59522),
        (28.243, 3.98, 1.85478),
        (-926.47, 3.0, None),  # 20
        (-40.093, 1.08, 1.76385),
        (-458.726, d22, None),
        (0.0, d23, None),
        (37.25, 4.66, 1.59522),
        (133.331, d25, None),  # 25
        (118.893, 5.48, 1.497),
        (-53.6, 0.18, None),
        (40.924, 1.49, 2.001),
        (26.603, 4.13, 1.497),
        (116.235, d30, None),  # 30
        (40.142, 2.87, 1.95906),
        (95.191, 1.49, 2.00069),
        (33.561, 4.2, None),
        (-770.312, 3.44, 1.48749),
        (-41.561, 0.18, None),  # 35
        (395.833, 6.22, 1.497),
        (-24.801, 1.68, 1.95375),
        (-124.306, 45.29, None),  # 38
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
