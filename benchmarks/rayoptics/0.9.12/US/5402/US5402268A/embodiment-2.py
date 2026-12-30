"""Telephoto lens, 13 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d8, d14, d21
    1: (1e10, 0.997, 5.9902, 39.633, 70.531339),
    2: (483.5721, 6.7871, 20.4654, 25.1578, 70.528705),
    3: (278.4238, 0.997, 40.6025, 5.0208, 70.525385),
}


def rows(d5, d8, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (219.515, 2.5, 1.80384),  # 1
        (95.411, 7.0, 1.49782),
        (-215.817, 0.3, None),
        (72.028, 6.0, 1.49782),
        (515.631, d5, None),  # 5
        (82.825, 2.5, 1.86994),
        (39.674, 8.0, 1.6968),
        (229.416, d8, None),
        (118.583, 2.0, 1.6172),
        (29.047, 5.0, 1.80384),  # 10
        (57.872, 4.0, None),
        (-123.385, 4.0, 1.80384),
        (-62.418, 3.0, 1.64),
        (46.398, d14, None),
        (-17676.956, 2.0, 1.6727),  # 15
        (87.569, 6.0, 1.603),
        (-56.202, 41.5, None),
        (-61.913, 2.5, 1.7481),
        (7559.136, 0.4, None),
        (111.209, 6.0, 1.53172),  # 20
        (-121.521, d21, None),  # 21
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
