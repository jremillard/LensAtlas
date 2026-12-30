"""Folded night vision objective, 40 degrees, F/1.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 800.0  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.50276, 3.2, 1.867922),  # 1
    (0.0, 2.4, None),
    (-72.543, 1.8, 1.690253),
    (15.265, 2.555, None),
    (0.0, 1.0, None),  # 5
    (0.0, 10.0, 1.510776),
    (0.0, 10.0, 1.510776),
    (0.0, 1.0, None),
    (28.7, 2.0, 1.521206),
    (30.88, 4.0, 1.867922),  # 10
    (-69.0, 0.1, None),
    (40.212, 7.5, 1.61286),
    (-20.0, 2.0, 1.785057),
    (57.8, 1.0, None),
    (57.8, 6.0, 1.867922),  # 15
    (-57.8, 6.172842, None),
    (-15.35, 2.0, 1.785057),
    (-75.44608, 1.522691, None),
    (0.0, 3.81, 1.480236),
    (0.0, 0.025394, None),  # 20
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
