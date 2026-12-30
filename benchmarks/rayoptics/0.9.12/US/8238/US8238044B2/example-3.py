"""Camera lens, 16 elements, 198 mm, f/3.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d17, d22, d29
    1: (9.72009, 25.44056, 27.52794, 3.05288, 41.2322),
    2: (19.44212, 15.71854, 12.21742, 18.3634, 41.26834),
    3: (30.03625, 5.1244, 1.81442, 28.7664, 41.23514),
}


def rows(d11, d16, d17, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (129.7596, 9.3, 1.696797),  # 1
        (-731.2617, 1.0, None),
        (76.956, 9.2, 1.49782),
        (259.2427, 4.2, None),
        (-301.5232, 3.5, 1.80384),  # 5
        (206.8971, 0.1, None),
        (118.7575, 8.5, 1.49782),
        (-274.2081, 0.1952, None),
        (52.1747, 3.5, 1.794997),
        (31.0793, 11.2, 1.49782),  # 10
        (152.0694, d11, None),
        (388.1555, 2.5, 1.788001),
        (34.2544, 4.3, None),
        (-296.4558, 2.3, 1.62041),
        (26.4313, 5.5, 1.75692),  # 15
        (96.9634, d16, None),
        (0.0, d17, None),
        (-1970.5204, 3.5, 1.49782),
        (-78.6469, 0.5, None),
        (50.2171, 8.0, 1.49782),  # 20
        (-32.7001, 1.8, 1.80384),
        (-56.212, d22, None),
        (-106.7266, 5.0, 1.784723),
        (-34.9543, 1.8, 1.63854),
        (35.7172, 12.3237, None),  # 25
        (45.5316, 7.0, 1.804),
        (-1028.7209, 0.5, None),
        (-1610.348, 2.0, 1.84666),
        (85.1001, d29, None),  # 29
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
