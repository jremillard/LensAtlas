"""Wide-angle lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (1e10, 46.745, 179.14908),
    2: (975.537959, 35.047, 190.847311),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (438.335, 24.397, 1.5168),  # 1
        (1229.755, 0.586, None),
        (124.948, 9.759, 1.618),
        (65.468, d4, None),
        (152.654, 6.343, 1.6968),  # 5
        (59.188, 19.518, None),
        (0.0, 19.518, 1.683),
        (-574.053, 1.61, None),
        (215.886, 5.855, 1.7856),
        (71.298, 8.149, None),  # 10
        (105.621, 48.794, 1.834),
        (-139.318, 15.761, None),
        (-710.544, 19.518, 1.84666),
        (199.316, 8.783, None),
        (-630.648, 13.175, 1.618),  # 15
        (-86.273, 0.586, None),
        (544.965, 7.319, 1.834),
        (100.297, 30.741, 1.51728),
        (-126.602, d19, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
