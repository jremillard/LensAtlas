"""Rod-shaped stereo attachment for a surgical microscope, 60 degrees, 8x. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (28.387, 3.0, 1.60562),  # 1
    (-14.855, 1.0, 1.7847),
    (-35.227, 0.0, None),
    (0.0, 48.62, 1.65113),
    (0.0, 0.0, None),  # 5
    (20.833, 4.0, 1.60342),
    (-7.9433, 2.0, 1.7847),
    (-15.51, 0.0, None),
    (0.0, 53.85, 1.65113),
    (0.0, 0.0, None),  # 10
    (15.51, 2.0, 1.7847),
    (7.9433, 4.0, 1.60342),
    (-7.9433, 2.0, 1.7847),
    (-15.51, 0.0, None),
    (0.0, 53.85, 1.65113),  # 15
    (0.0, 0.0, None),
    (15.51, 2.0, 1.7847),
    (7.9433, 4.0, 1.60342),
    (-7.9433, 2.0, 1.7847),
    (-15.51, 0.0, None),  # 20
    (0.0, 53.85, 1.65113),
    (0.0, 0.0, None),
    (19.5208, 3.0, 1.61772),
    (-9.60378, 1.0, 1.7847),
    (-40.4719, 0.0, None),  # 25
    (11.1552, 2.0, 1.60342),
    (-250.0, 0.0, None),
    (0.0, 17.11, 1.72825),
    (0.0, 0.5, None),
    (-6.1514, 2.0, 1.72825),  # 30
    (-3.25855, 1.0, 1.56384),
    (69.5948, 1.0, None),
    (-3.37032, 1.0, 1.60562),
    (-11.0651, 1.0, None),
    (-3.79897, 1.5, 1.5168),  # 35
    (-8.59761, 46.0, None),  # 36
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
