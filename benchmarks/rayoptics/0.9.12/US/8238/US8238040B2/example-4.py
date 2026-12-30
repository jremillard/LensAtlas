"""Zoom lens, 17 elements, 25.1 to 126.2 mm, f/4.1 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d26, d31
    1: (2.0, 23.6, 8.3, 38.638243),
    2: (20.4, 11.7, 2.0, 55.416816),
    3: (44.5, 0.8, 1.3, 73.071403),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.3227e-05, -3.1411e-08, 4.7444e-11, -3.4386e-14),
    13: (0.0, -3.0232e-06, -1.7328e-08, 8.5264e-12, -8.7463e-14),
    27: (-31.0, -1.9754e-05, -1.5618e-08, 4.1974e-11, -1.1273e-13),
}  # fmt: skip


def rows(d5, d13, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (193.0235, 2.0, 1.84666),  # 1
        (83.8012, 7.5, 1.59318),
        (-963.4411, 0.1, None),
        (55.7667, 6.3, 1.755),
        (141.2394, d5, None),  # 5
        (190.7683, 1.2, 1.816),
        (14.088, 8.0, None),
        (-22.9439, 1.0, 1.795),
        (-41.9612, 0.1, None),
        (49.9757, 4.2, 1.84666),  # 10
        (-35.3487, 0.5, None),
        (-28.1383, 1.0, 1.8061),
        (1638.3373, d13, None),
        (0.0, 1.4, None),
        (166.9279, 2.6, 1.755),  # 15
        (-127.4741, 0.5, None),
        (25.9521, 1.5, 1.84666),
        (16.604, 7.5, 1.48749),
        (-80.1801, 0.1, None),
        (39.1993, 3.4, 1.59318),  # 20
        (4775.8297, 2.5, None),
        (-87.5191, 3.5, 1.85026),
        (-23.6805, 1.0, 1.755),
        (53.283, 3.0, None),
        (-176.2204, 1.0, 1.713),  # 25
        (-943.5176, d26, None),
        (739.664, 5.7, 1.58913),
        (-21.1537, 0.1, None),
        (-53.7866, 4.0, 1.48749),
        (-21.3293, 2.0, 1.85026),  # 30
        (-73.88, d31, None),  # 31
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
