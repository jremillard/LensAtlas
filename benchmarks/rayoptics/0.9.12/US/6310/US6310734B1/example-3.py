"""Camera lens, 6 elements, 100 mm, f/6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.232, 6.11, 1.65844),  # 1
    (101.079, 0.0, None),
    (101.079, 3.101, 1.59551),
    (17.209, 2.112, None),
    (25.564, 3.345, 1.63854),  # 5
    (37.146, 14.888, None),
    (-47.324, 3.266, 1.63854),
    (-27.756, 1.74, None),
    (-17.528, 3.101, 1.59551),
    (-116.615, 0.0, None),  # 10
    (-116.615, 6.019, 1.65844),
    (-23.603, 95.229768, None),  # 12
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
