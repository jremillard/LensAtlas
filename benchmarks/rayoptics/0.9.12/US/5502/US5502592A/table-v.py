"""Infrared fisheye lens that sees 270 degrees, f/1, 8 to 12 um. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (48.513, 1.403, 4.00431),  # 1
    (28.536, 73.303, None),
    (247.086, 1.684, 4.00431),
    (-333.311, 2.987, None),
    (-25.535, 1.684, 4.00431),  # 5
    (-36.016, 23.728, None),
    (-1269.995, 1.964, 4.00431),
    (-100.611, 0.056, None),
    (21.206, 1.964, 4.00431),
    (25.32, 3.384, None),  # 10
    (0.0, 16.286, None),  # 11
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
