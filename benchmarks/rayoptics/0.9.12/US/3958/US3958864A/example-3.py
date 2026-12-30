"""Camera lens, 8 elements, 1 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.0864, 0.1022, 1.623),  # 1
    (0.7487, 0.341, None),
    (-4.384, 0.2463, 1.685),
    (-2.2654, 0.0025, None),
    (1.0208, 0.0575, 1.744),  # 5
    (0.6236, 0.245, None),
    (1.0135, 0.5112, 1.744),
    (-1.169, 0.2035, 1.596),
    (-1.2761, 0.2186, None),
    (-0.8662, 0.0407, 1.847),  # 10
    (1.7584, 0.0739, None),
    (-1.4808, 0.1207, 1.731),
    (-0.7486, 0.0028, None),
    (5.15, 0.1428, 1.729),
    (-1.11751, 1.2587, None),  # 15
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
