"""Camera lens, 12 elements, 57.57 to 57 mm, f/1.43 to 1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d23
    1: (5.33, 11.03, 40.435433),
    2: (4.72, 11.79, 40.28165),
    3: (6.44, 9.65, 40.710481),
}

ASPHERES = {  # surface: K, A4, A6, A8
    23: (0.0, 4.52438e-06, -5.73009e-10, 4.20022e-12),
}  # fmt: skip


def rows(d8, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (73.117, 8.54, 1.83481),  # 1
        (529.326, 2.85, None),
        (567.053, 2.5, 1.53172),
        (38.089, 14.65, None),
        (-57.716, 2.5, 1.68948),  # 5
        (100.195, 8.53, None),
        (129.031, 8.39, 1.7725),
        (-72.534, d8, None),
        (220.348, 3.52, 1.8081),
        (-939.941, 0.42, None),  # 10
        (36.216, 10.0, 1.816),
        (829.783, 3.0, 1.72047),
        (28.894, 9.25, None),
        (0.0, d14, None),
        (-32.944, 1.8, 1.65412),  # 15
        (95.642, 0.0, None),
        (53.37, 7.95, 1.816),
        (-50.351, 2.61, None),
        (-55.805, 5.99, 1.59522),
        (-28.239, 1.8, 1.69895),  # 20
        (-174.528, 3.11, None),
        (105.03, 5.85, 1.7725),
        (-67.535, d23, None),  # 23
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
