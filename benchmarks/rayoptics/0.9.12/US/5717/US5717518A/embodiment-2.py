"""Ultraviolet objective with mirrors for wafer inspection, NA 0.9, 0.2 to 0.4 µm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 245.0  # nm
STOP = 1  # not given in the patent
EPD = 0.58  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-67.007, 4.0, 1.51027),  # 1
    (50.308, 2.0, None),
    (120.297, 6.0, 1.51027),
    (-37.494, 30.636, None),
    (24.138, 10.0, 1.51027),  # 5
    (13.441, 9.532, None),
    (-13.518, 7.546, 1.51027),
    (-17.997, 1.0, None),
    (34.465, 6.0, 1.51027),
    (-517.022, 1.0, None),  # 10
    (18.268, 10.0, 1.51027),
    (965.352, 4.181, None),
    (-30.177, 9.746, 1.51027),
    (-28.138, 7.892, None),
    (-19.346, 2.5, 1.51027),  # 15
    (-36.53, 1.0, None),
    (6.687, 5.026, 1.51027),
    (2.044, 0.017, None),
    (2.044, 2.0, 1.46918),
    (-90.635, 36.108, None),  # 20
    (-908.968, 7.0, 1.51027),
    (-1000.0, -7.0, "mirror"),
    (-908.968, -36.0, None),
    (48.244, -9.5, 1.51027),
    (63.204, 9.5, "mirror"),  # 25
    (48.244, 36.0, None),
    (-908.968, 7.0, 1.51027),
    (-1000.0, 1.5, None),  # 28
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
