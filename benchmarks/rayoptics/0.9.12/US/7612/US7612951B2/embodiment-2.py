"""Zoom projection lens, 16 elements, 35.38 to 45.91 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12, d16, d19, d29, d37
    1: (17.174, 40.81, 3.985, 30.07, 7.581, 4.196, 0.5295643),
    2: (17.174, 25.716, 19.079, 20.351, 11.188, 10.308, 0.5300013),
    3: (17.174, 13.175, 31.62, 10.286, 16.21, 15.351, 0.5304653),
}


def rows(d8, d10, d12, d16, d19, d29, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (99.18, 11.431, 1.58913),  # 1
        (11824.525, 1.851, None),
        (108.956, 4.196, 1.48749),
        (42.769, 12.004, None),
        (-2307.391, 2.9, 1.58913),  # 5
        (63.884, 11.679, None),
        (-57.327, 2.6, 1.72342),
        (281.604, d8, None),
        (-216.928, 10.0, 1.713),
        (-60.538, d10, None),  # 10
        (81.424, 6.3, 1.7433),
        (1059.311, d12, None),
        (-139.477, 2.2, 1.5168),
        (66.098, 0.01, 1.55),
        (66.098, 4.963, 1.834),  # 15
        (597.85, d16, None),
        (0.0, 1.0, None),
        (66.298, 3.425, 1.497),
        (209.024, d19, None),
        (46.3, 6.522, 1.497),  # 20
        (-74.547, 0.233, None),
        (-123.878, 1.7, 1.64769),
        (36.075, 8.986, None),
        (-28.373, 1.9, 1.8061),
        (63.891, 0.01, 1.55),  # 25
        (63.891, 9.525, 1.618),
        (-39.913, 0.1, None),
        (136.466, 8.543, 1.497),
        (-69.653, d29, None),
        (248.66, 4.18, 1.497),  # 30
        (-280.599, 0.1, None),
        (100.092, 5.761, 1.78472),
        (-536.25, 20.0, None),
        (0.0, 36.0, 1.56883),
        (0.0, 4.0, None),  # 35
        (0.0, 3.0, 1.48749),
        (0.0, d37, None),  # 37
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
out["f_30_33"] = focal_length(build(table[29:33]))
print(json.dumps(out))
