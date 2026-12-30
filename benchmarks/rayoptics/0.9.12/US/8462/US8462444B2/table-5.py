"""Zoom lens, 9 elements, 20.6 to 48.5 mm, f/3.57 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.94  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d18
    1: (1e10, 21.471, 2.745, 7.153, 20.834),
    2: (1e10, 7.605, 4.607, 5.291, 30.759),
    3: (1e10, 1.5, 6.604, 3.293, 40.73),
    4: (200.0, 24.827, 2.745, 7.153, 20.834),
    5: (200.0, 10.962, 4.607, 5.291, 30.759),
    6: (200.0, 4.856, 6.604, 3.293, 40.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (3.2, 8.325631e-05, 2.758356e-07, 6.011031e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (38.815, 1.22, 1.7433),  # 1
        (14.071, 6.33, None),
        (-59.574, 1.1, 1.56883),
        (59.574, 0.1, None),
        (26.665, 2.1, 1.92286),  # 5
        (51.016, d6, None),
        (22.772, 2.35, 1.48749),
        (-35.813, 0.91, None),
        (19.836, 3.0, 1.70154),
        (-31.529, 0.65, 1.84666),  # 10
        (41.101, 2.1, None),
        (0.0, d12, None),
        (-36.801, 0.9, 1.497),
        (36.801, d14, None),
        (50.382, 2.8, 1.58913),  # 15
        (-20.289, 1.16, None),
        (-15.495, 1.4, 1.58144),
        (-32.678, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 20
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
