"""Camera lens, 11 elements, 50.644 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (45.903, 5.79, 1.83481),  # 1
    (27.505, 5.59, None),
    (77.934, 5.81, 1.84666),
    (26.73, 9.68, None),
    (95.73, 9.99, 1.883),  # 5
    (-47.642, 9.99, 1.48749),
    (33.802, 10.0, 1.816),
    (70.562, 2.23, None),
    (-48.198, 4.04, 1.62041),
    (-28.896, 9.86, None),  # 10
    (0.0, 8.0, None),
    (33.642, 5.0, 1.84666),
    (46.383, 6.66, None),
    (-261.75, 1.29, 1.7552),
    (27.778, 12.63, 1.497),  # 15
    (-19.183, 1.59, 1.7),
    (-43.227, 0.2, None),
    (-118.58, 3.49, 1.83481),
    (-50.249, 61.402734, None),  # 19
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
