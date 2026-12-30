"""Camera lens, 11 elements, 1 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.38273, 0.139963, 1.63854),  # 1
    (1.61177, 0.370064, None),
    (-52.57847, 0.244159, 1.6727),
    (-4.06399, 0.301373, None),
    (1.98189, 0.406607, 1.744),  # 5
    (0.83213, 0.954689, None),
    (-1.00073, 0.643115, 1.62299),
    (-1.38657, 0.088154, None),
    (4.65051, 0.300803, 1.62299),
    (-3.79456, 0.001678, None),  # 10
    (1.71929, 0.334326, 1.70181),
    (7.69345, 0.341608, None),
    (5.24069, 0.093388, 1.80518),
    (1.26146, 0.211105, None),
    (7.85137, 0.108288, 1.80518),  # 15
    (1.57841, 0.319259, 1.48749),
    (-2.70741, 0.001678, None),
    (1.87531, 0.181039, 1.65844),
    (-300.6715, 0.001678, None),
    (4.84509, 0.326071, 1.62299),  # 20
    (-23.38907, 1.37352, None),  # 21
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
