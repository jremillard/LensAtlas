"""Ultraviolet objective with mirrors for wafer inspection, NA 0.9, 0.2 to 0.4 µm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 245.0  # nm
STOP = 1  # not given in the patent
EPD = 0.58  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1105.7, 4.0, 1.51027),  # 1
    (53.051, 2.5, None),
    (284.061, 5.0, 1.51027),
    (-57.181, 60.0, None),
    (39.782, 15.0, 1.51027),  # 5
    (13.379, 7.977, None),
    (-12.955, 5.169, 1.51027),
    (-17.192, 1.0, None),
    (42.964, 8.0, 1.51027),
    (-55.269, 1.0, None),  # 10
    (18.436, 8.0, 1.51027),
    (91.574, 6.253, None),
    (-20.802, 4.0, 1.51027),
    (-21.768, 17.12, None),
    (7.217, 5.494, 1.51027),  # 15
    (2.259, 3.0, 1.46918),
    (-11.76, 1.5, 1.51027),
    (373.721, 39.73, None),
    (0.0, 7.0, 1.51027),
    (0.0, -7.0, "mirror"),  # 20
    (0.0, -36.0, None),
    (50.47, -9.5, 1.51027),
    (64.29, 9.5, "mirror"),
    (50.47, 36.0, None),
    (0.0, 7.0, 1.51027),  # 25
    (0.0, 1.5, None),  # 26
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
