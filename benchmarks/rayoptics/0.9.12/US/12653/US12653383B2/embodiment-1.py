"""Small microscope objective for living tissue, 3x NA 0.5, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1.012  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-12.021, 1.663, 1.963),  # 1
    (-3.449, 0.12, None),
    (2.331, 1.911, 1.854779),
    (0.842, 1.025, None),
    (-1.712, 2.5, 1.755),  # 5
    (-2.074, 0.119, None),
    (11.7, 1.525, 1.52841),
    (-2.303, 0.949, 1.854779),
    (-6.446, 0.12, None),
    (5.901, 2.432, 1.52841),  # 10
    (-10.108, 1.624, None),
    (2.562, 2.503, 1.891899),
    (0.0, 0.5, 1.333044),  # 13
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
