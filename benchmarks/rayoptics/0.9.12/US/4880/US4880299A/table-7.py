"""Laser scanning lens, 7 elements, 50 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 20.42, None),  # 1
    (-29.253, 2.5, 1.51508),
    (81.494, 5.82, None),
    (-56.324, 7.408, 1.51508),
    (-39.509, 0.012, None),  # 5
    (115.612, 5.414, 1.51508),
    (-54.138, 9.995, None),
    (57.246, 6.927, 1.61052),
    (-292.997, 16.896, None),
    (67.687, 6.637, 1.74969),  # 10
    (-350.764, 3.153, None),
    (-74.159, 2.387, 1.51508),
    (28.396, 4.811, None),
    (229.052, 2.58, 1.74969),
    (-103.592, 31.563631, None),  # 15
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
