"""Infrared endoscope that shows heat, 3 to 5 µm, 68 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.48  # no value depends on it
DISTANCE = 50.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, 1.6239),  # 1
    (0.0, 0.2, None),
    (57.58571, 0.3987758, 4.0159),
    (9.425214, 0.5789028, None),
    (88.87686, 7.627548, 4.0159),  # 5
    (-15.36183, 3.957111, None),
    (38.17246, 1.559314, 4.0159),
    (47.898, 0.3581245, None),
    (146.2148, 2.402521, 4.0159),
    (15.72048, 0.4595021, None),  # 10
    (-13.73784, 0.3845466, 4.0159),
    (-6.854572, 2.022597, None),
    (855.4531, 2.067545, 4.0159),
    (-21.05445, 0.07877675, None),
    (6793.881, 10.0609, 4.0159),  # 15
    (0.0, 12.2791, 4.0159),
    (-21.67682, 0.2, None),
    (55.27044, 1.082979, 4.0159),
    (21.05387, 1.347465, None),
    (0.0, 45.0, 4.0159),  # 20
    (0.0, 0.0, None),
    (0.0, 2.0, 4.0159),
    (-50.7869, 0.2, None),
    (50.7869, 2.0, 4.0159),
    (0.0, 0.0, None),  # 25
    (0.0, 45.0, 4.0159),
    (0.0, 1.347465, None),
    (-21.05387, 1.082979, 4.0159),
    (-55.27044, 0.2, None),
    (21.67682, 12.2791, 4.0159),  # 30
    (0.0, 12.2791, 4.0159),
    (-21.67682, 0.2, None),
    (55.27044, 1.082979, 4.0159),
    (21.05387, 1.347465, None),
    (0.0, 45.0, 4.0159),  # 35
    (0.0, 0.0, None),
    (0.0, 2.0, 4.0159),
    (-50.7869, 0.2, None),
    (50.7869, 2.0, 4.0159),
    (0.0, 0.0, None),  # 40
    (0.0, 45.0, 4.0159),
    (0.0, 1.347465, None),
    (-21.05387, 1.082979, 4.0159),
    (-55.27044, 0.2, None),
    (21.67682, 12.2791, 4.0159),  # 45
    (0.0, 12.2791, 4.0159),
    (-21.67682, 0.2, None),
    (55.27044, 1.082979, 4.0159),
    (21.05387, 1.347465, None),
    (0.0, 45.0, 4.0159),  # 50
    (0.0, 0.0, None),
    (0.0, 2.0, 4.0159),
    (-50.7869, 0.2, None),
    (50.7869, 2.0, 4.0159),
    (0.0, 0.0, None),  # 55
    (0.0, 45.0, 4.0159),
    (0.0, 1.347465, None),
    (-21.05387, 1.082979, 4.0159),
    (-55.27044, 0.2, None),
    (21.67682, 5.0, 4.0159),  # 60
    (53.0202, 7.190098, 4.0159),
    (-1181.617, 20.0, 4.0159),
    (100.0, 4.0, None),
    (220.3955, 35.78447, 4.0159),
    (-65.86031, 4.0, None),  # 65
    (39.62417, 2.0, 4.0159),
    (59.62065, 50.0, None),  # 67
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
print(json.dumps(out))
