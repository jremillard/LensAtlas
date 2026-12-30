"""Scan lens made only of cylinder lenses, 241 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-80.4545, 21.4859, 1.81981),  # 1
    (-98.392, 3.8379, None),
    (1288.08, 25.4, 1.81981),
    (-449.778, 49.4792, None),
    (654.439, 35.56, 1.81981),  # 5
    (-460.24, 1.3081, None),
    (203.36, 17.6657, 1.81981),
    (168.93, 100.8888, None),
    (-161.709, 53.1647, 1.81981),
    (-251.0, 0.9398, None),  # 10
    (849.587, 31.75, 1.81981),
    (-1001.64, 42.4155, None),
    (0.0, 25.4, 1.81981),
    (0.0, 10.2641, None),  # 14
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
out["fy"] = focal_length(lens)
out["bf"] = focus(lens)
out["image_height_13.5"] = None  # this program cannot calculate it
out["image_height_19.09"] = None  # this program cannot calculate it
out["image_height_23.38"] = None  # this program cannot calculate it
out["image_height_27"] = None  # this program cannot calculate it
print(json.dumps(out))
