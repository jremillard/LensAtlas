"""Wide projection lens for a flat television, 14.99 mm, field 66 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.75  # no value depends on it
DISTANCE = 450.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (4.962903, 9.226e-06, -2.2374e-09),
    2: (-1.10154, 1.42531e-05, 1.7211e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.11788, 3.8, 1.492),  # 1
    (27.04569, 11.13842, None),
    (98.74432, 2.6, 1.589128),
    (25.77401, 9.930264, None),
    (-31.29662, 2.8, 1.755199),  # 5
    (67.49116, 4.282723, None),
    (220.74214, 8.773917, 1.603419),
    (-44.24024, 0.2, None),
    (112.26585, 9.423619, 1.581439),
    (-55.00218, 61.353965, None),  # 10
    (0.0, 10.715968, None),
    (-127.00206, 2.8, 1.716998),
    (19.19043, 8.979675, 1.755199),
    (-66.44009, 7.543979, None),
    (183.11477, 7.792129, 1.487489),  # 15
    (-21.06304, 2.2, 1.755198),
    (38.99451, 8.486305, 1.487489),
    (-44.24024, 0.2, None),
    (55.00218, 8.598881, 1.60311),
    (-55.00218, 5.0, None),  # 20
    (0.0, 1.0, 1.516798),
    (0.0, 1.5, None),
    (0.0, 1.0, 1.516798),
    (0.0, 1.5, 1.55),
    (0.0, 55.2, 1.846662),  # 25
    (0.0, 0.7, 1.516798),
    (0.0, 2.5, None),
    (0.0, 1.1, 1.516798),
    (0.0, 0.0, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
