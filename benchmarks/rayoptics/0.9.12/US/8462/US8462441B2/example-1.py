"""Zoom lens, 12 elements, 6.9 to 65.6 mm, f/2.88 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d13, d18, d20, d22
    1: (0.6, 23.69, 10.67, 7.91, 0.595836),
    2: (13.67, 10.62, 4.81, 13.77, 0.60464),
    3: (21.69, 2.6, 9.95, 8.63, 0.564786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00014998, -1.3336e-05, 3.3487e-07, -1.7894e-08),
    14: (0.0, -0.0001491, 1.6548e-06, -2.1605e-08, 0.0),
    15: (0.0, 8.2952e-05, 2.7104e-06, -4.4326e-08, 0.0),
    19: (0.0, 8.5816e-05, 5.9896e-06, -5.6888e-08, 0.0),
    20: (0.0, 0.00016456, 8.2568e-06, -9.7844e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (48.624, 1.1, 1.846),  # 1
        (24.033, 4.6, 1.497),
        (-532.076, 0.2, None),
        (23.285, 3.1, 1.835),
        (72.709, d5, None),  # 5
        (50.458, 0.8, 1.883),
        (5.841, 0.05, 1.513),
        (5.503, 3.09, None),
        (-15.246, 0.6, 1.835),
        (92.983, 0.2, None),  # 10
        (15.745, 2.05, 1.805),
        (-15.745, 0.6, 1.729),
        (-135.773, d13, None),
        (10.341, 3.09, 1.583),
        (-19.776, 3.02, None),  # 15
        (16.366, 1.46, 1.497),
        (-737.277, 0.6, 1.846),
        (8.924, d18, None),
        (12.578, 2.36, 1.516),
        (-61.875, d20, None),  # 20
        (0.0, 1.6, 1.516),
        (0.0, d22, None),  # 22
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
