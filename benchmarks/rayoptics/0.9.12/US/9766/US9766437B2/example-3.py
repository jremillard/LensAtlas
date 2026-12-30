"""Endoscope objective, 7 elements, f/3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.033  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (19.6, 0.8886, 2.35204),
    2: (2.94, 2.68265, 0.55799),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.392, 1.88815),  # 1
        (1.1978, 0.7258, None),
        (0.0, 0.539, 1.51965),
        (0.0, 0.0916, None),
        (-8.5445, 0.3562, 1.82017),  # 5
        (2.0068, 0.6236, 1.93429),
        (9.6984, d7, None),
        (1.7412, 0.4266, 1.85504),
        (1.6907, d9, None),
        (0.0, 0.0434, None),  # 10
        (4.8299, 1.21, 1.57392),
        (-1.1335, 0.2744, 2.01169),
        (-2.2552, 0.049, None),
        (14.3813, 0.5466, 1.48915),
        (-2.5615, 0.5929, None),  # 15
        (0.0, 4.508, 1.73234),
        (0.0, 0.784, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
