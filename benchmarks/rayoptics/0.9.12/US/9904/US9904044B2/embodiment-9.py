"""Zoom lens, 14 elements, 16 to 48 mm, f/3.75 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.8  # no value depends on it

POSITIONS = {  # d6, d9, d11, d17, d19, d22, d25
    1: (36.52, 1.45, 3.34, 4.04, 0.93, 0.41, 48.834238),
    2: (8.57, 10.25, 22.49, 2.99, 1.07, 1.31, 48.864809),
    3: (1.79, 1.74, 37.78, 0.54, 0.82, 4.02, 48.827085),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.99107, 6.86067e-06, -4.69819e-09, 8.70648e-12, -8.07592e-15, 3.85102e-18),
    10: (0.0, -4.23189e-06, 5.49762e-09, -5.93754e-11, 2.58567e-13, -4.29357e-16),
}  # fmt: skip


def rows(d6, d9, d11, d17, d19, d22, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (140.746, 2.7, 1.48749),  # 1
        (21.653, 27.58, None),
        (-61.487, 1.5, 1.719995),
        (82.175, 2.3, None),
        (76.776, 5.8, 1.651597),  # 5
        (-886.071, d6, None),
        (152.802, 7.08, 1.613397),
        (-30.721, 1.35, 1.805181),
        (-69.806, d9, None),
        (51.136, 6.23, 1.496999),  # 10
        (-49.958, d11, None),
        (0.0, 1.7, None),
        (-45.913, 0.8, 1.834807),
        (14.211, 4.64, 1.84666),
        (532.716, 4.79, None),  # 15
        (-17.516, 1.2, 1.517417),
        (5082.028, d17, None),
        (261.67, 2.95, 1.59522),
        (-23.638, d19, None),
        (-110.686, 3.77, 1.59522),  # 20
        (-16.345, 0.9, 2.0033),
        (-21.793, d22, None),
        (126.887, 4.76, 1.59522),
        (-19.855, 0.9, 1.95375),
        (-77.053, d25, None),  # 25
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
