"""Close-up attachment with its main lens, 0.455 to 1.087 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (9.3, 77.42553),
    2: (11.58, 127.3183),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (77.648, 6.0, 1.7725),  # 1
        (-501.613, 3.54, None),
        (-66.781, 2.8, 1.64769),
        (140.996, 3.74, None),
        (-76.712, 4.4, 1.834),  # 5
        (-48.596, 1.0, None),
        (46.5, 4.4, 1.72),
        (95.9, 0.2, None),
        (25.064, 4.8, 1.6779),
        (48.8, 2.8, 1.62004),  # 10
        (17.75, d11, None),
        (0.0, 4.0, None),
        (-83.484, 2.5, 1.744),
        (-43.469, 3.45, None),
        (-28.598, 9.0, 1.74077),  # 15
        (-168.97, 10.0, 1.72),
        (-33.124, d17, None),  # 17
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
out["f_attachment"] = focal_length(build(table[0:6]))
print(json.dumps(out))
