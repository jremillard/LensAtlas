"""Endoscope objective, 9 elements, 1 mm, f/3.9344. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it
DISTANCE = 22.0695  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0736, 1.7682),  # 1
    (0.0, 0.4414, 1.883),
    (1.792, 1.8538, None),
    (0.0, 0.5885, 1.494),
    (0.0, 0.4414, None),  # 5
    (-10.8567, 0.515, 1.883),
    (2.0319, 2.3541, 1.84666),
    (0.0, 0.9269, None),
    (2.1246, 1.0299, 1.48749),
    (2.1849, 1.7508, None),  # 10
    (0.0, 0.0883, None),
    (3.8563, 1.1182, 1.63854),
    (-1.6508, 0.4414, 1.883),
    (0.0, 0.7209, 1.69895),
    (-3.4414, 0.0441, None),  # 15
    (6.8607, 1.0593, 1.48749),
    (-3.5885, 0.5002, 1.95906),
    (-6.4384, 0.5468, None),
    (0.0, 0.1471, 2.2089),
    (0.0, 0.2943, 1.51633),  # 20
    (0.0, 0.3604, None),
    (0.0, 2.0789, 1.63854),
    (0.0, 0.0207, 1.51975),
    (0.0, 1.9378, 1.63854),
    (0.0, 1.1742, 1.63854),  # 25
    (0.0, 0.0177, 1.51975),
    (0.0, 0.515, 1.5051),
    (0.0, 0.0, None),  # 28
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
