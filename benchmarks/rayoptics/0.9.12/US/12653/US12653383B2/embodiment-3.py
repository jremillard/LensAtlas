"""Small microscope objective for living tissue, 3x NA 0.5, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.94  # no value depends on it
DISTANCE = 1.22  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-13.327, 1.711, 1.816),  # 1
    (-3.163, 1.409, None),
    (1.706, 1.031, 1.854779),
    (0.855, 1.087, None),
    (-1.565, 2.494, 1.6228),  # 5
    (-2.013, 0.12, None),
    (13.725, 2.308, 1.59522),
    (-2.26, 0.943, 1.854779),
    (-7.487, 0.115, None),
    (5.794, 1.318, 1.59522),  # 10
    (-36.342, 0.141, None),
    (3.546, 1.96, 1.816),
    (0.0, 2.15, 1.333044),  # 13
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
out["bf"] = focus(lens)
out["f1"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
