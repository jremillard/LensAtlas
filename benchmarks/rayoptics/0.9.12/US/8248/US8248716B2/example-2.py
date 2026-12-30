"""Camera lens, 9 elements, 12.284 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d16, d18
    1: (1e10, 2.17158, 15.092487),
    2: (152.41, 0.81998, 16.444087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00016516, -1.8552e-06, 9.3914e-09, 0.0, 0.0),
    4: (0.0, -3.973e-05, -5.561e-06, -1.4707e-08, -6.1975e-10, 0.0),
    15: (0.0, -8.424e-05, 1.1973e-06, -3.8484e-10, 0.0, 0.0),
    16: (0.0, 5.5262e-05, 1.9772e-06, -9.1438e-09, 4.4737e-10, -3.7042e-12),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (33.391, 1.3, 1.58913),  # 1
        (8.7, 2.563, None),
        (14.957, 1.5, 1.53113),
        (7.763, 2.402, None),
        (11.415, 3.37, 1.90366),  # 5
        (-12810.386, 1.128, None),
        (-18.543, 0.7, 1.84666),
        (-30.437, 1.869, 1.48749),
        (-13.512, 2.056, None),
        (0.0, 2.201, None),  # 10
        (-6.924, 0.7, 1.84666),
        (-41.871, 0.1, None),
        (115.593, 4.268, 1.72916),
        (-10.03, 0.1, None),
        (-26.464, 2.25, 1.53113),  # 15
        (-13.646, d16, None),
        (25.463, 3.821, 1.53113),
        (-121.573, d18, None),  # 18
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
