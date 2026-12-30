"""Oil immersion objective for polarizing microscopes, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-13.06, 1.56, 1.50378),  # 1
    (14.52, 0.01, 1.56444),
    (14.52, 4.82, 1.58144),
    (-18.69, 11.2, None),
    (17.07, 1.6, 1.6779),  # 5
    (7.78, 0.01, 1.56444),
    (7.78, 6.06, 1.43389),
    (-15.82, 0.01, 1.56444),
    (-15.82, 1.49, 1.59551),
    (111.95, 0.84, None),  # 10
    (9.4, 6.7, 1.497),
    (-9.39, 0.01, 1.56444),
    (-9.39, 1.09, 1.58144),
    (7.84, 0.01, 1.56444),
    (7.84, 4.1, 1.43875),  # 15
    (-118.41, 0.27, None),
    (5.32, 3.01, 1.497),
    (32.9, 0.1, None),
    (2.38, 2.78, 1.7865),
    (1.44, 0.01, 1.56444),  # 20
    (1.44, 0.3, 1.50378),
    (0.0, 0.13, 1.515),
    (0.0, 0.17, 1.521),  # 23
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
out["image"] = focus(lens)
print(json.dumps(out))
