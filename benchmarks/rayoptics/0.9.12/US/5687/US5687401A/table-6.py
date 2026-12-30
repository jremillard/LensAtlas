"""Zoom lens, 8 elements, 39.145 to 121.275 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (1.132, 8.214, 20.716, 7.0),
    2: (18.467, 2.633, 9.873, 26.34),
    3: (28.882, 1.982, 1.626, 59.655),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (56.746, -0.0002683, 1.343e-06, -2.187e-08, 1.125e-10),
    11: (-57.59, -6.78e-05, 6.62e-08, 7.68e-09, -4.916e-11),
    15: (1.086, -4.82e-06, -7.351e-09, 1.812e-10, -3.18e-13),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (28.187, 1.1, 1.67087),  # 1
        (20.775, 1.4, None),
        (20.786, 3.74, 1.51379),
        (81.03, d4, None),
        (88.447, 0.8, 1.83699),  # 5
        (12.093, 0.174, None),
        (12.313, 3.241, 1.8284),
        (43.605, d8, None),
        (0.0, 3.185, None),
        (-59.963, 2.278, 1.80773),  # 10
        (38.406, 0.1, None),
        (46.833, 6.96, 1.64422),
        (-12.937, d13, None),
        (-41.763, 3.284, 1.84666),
        (-25.331, 2.635, None),  # 15
        (-17.159, 1.5, 1.70868),
        (192.364, d17, None),  # 17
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
