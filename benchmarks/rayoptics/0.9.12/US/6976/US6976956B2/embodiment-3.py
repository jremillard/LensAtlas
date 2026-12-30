"""Stereo endoscope with relay lenses, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.093  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.7682),  # 1
    (0.0, 0.3, None),
    (3.8772, 1.527, 1.883),
    (0.7999, 0.449, None),
    (0.0, 0.4, 1.8061),  # 5
    (0.0, 2.774, 1.8061),
    (-2.6393, 0.3, None),
    (-4.444, 0.4, 1.62004),
    (13.0243, 0.643, 1.788),
    (-3.4953, 0.3, None),  # 10
    (6.6459, 1.858, 1.60311),
    (-1.6646, 0.416, 1.84666),
    (-2.4857, 0.3, None),
    (-2.4171, 0.4, 1.78472),
    (-5.1842, 0.4, 1.6968),  # 15
    (-5.8028, 7.5, None),
    (17.0269, 39.876, 1.51633),
    (-9.1442, 6.48, 1.85026),
    (-25.2664, 0.3, None),
    (38.6357, 1.0, 1.8061),  # 20
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-38.6357, 0.3, None),
    (25.2664, 6.48, 1.85026),
    (9.1442, 39.876, 1.51633),  # 25
    (-17.0269, 10.0, None),
    (17.0269, 39.876, 1.51633),
    (-9.1442, 6.48, 1.85026),
    (-25.2664, 0.3, None),
    (38.6357, 1.0, 1.8061),  # 30
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-38.6357, 0.3, None),
    (25.2664, 6.48, 1.85026),
    (9.1442, 39.876, 1.51633),  # 35
    (-17.0269, 10.0, None),
    (17.0269, 39.876, 1.51633),
    (-9.1442, 6.48, 1.85026),
    (-25.2664, 0.3, None),
    (38.6357, 1.0, 1.8061),  # 40
    (0.0, 10.0, 1.51633),
    (0.0, 1.0, 1.8061),
    (-38.6357, 0.3, None),
    (25.2664, 6.48, 1.85026),
    (9.1442, 39.876, 1.51633),  # 45
    (-17.0269, 5.001, None),  # 46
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
