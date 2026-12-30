"""Infrared endoscope with an infrared camera lens, 4.5 µm, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.44  # no value depends on it
DISTANCE = 38.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.6239),  # 1
    (0.0, 0.2823707, None),
    (-33.63722, 7.82269, 4.0159),
    (-28.4607, 3.321847, None),
    (0.0, 2.934969, 2.5102),  # 5
    (21.22424, 0.8502458, None),
    (-23.87346, 2.440304, 4.0159),
    (-10.51052, 3.243984, None),
    (44.92244, 35.42545, 4.0159),
    (-44.92244, 2.933372, None),  # 10
    (-67.0306, 39.93511, 4.0159),
    (-50.79746, 2.44055, None),
    (23.87346, 10.38484, 4.0159),
    (16.17904, 1.191465, None),
    (-16.17904, 10.38484, 4.0159),  # 15
    (-23.87346, 2.44055, None),
    (50.79746, 39.93511, 4.0159),
    (67.0306, 2.933372, None),
    (44.92244, 35.42545, 4.0159),
    (-44.92244, 2.933372, None),  # 20
    (-67.0306, 39.93511, 4.0159),
    (-50.79746, 2.44055, None),
    (23.87346, 10.38484, 4.0159),
    (16.17904, 1.191465, None),
    (-16.17904, 10.38484, 4.0159),  # 25
    (-23.87346, 2.44055, None),
    (50.79746, 39.93511, 4.0159),
    (67.0306, 2.933372, None),
    (44.92244, 4.360447, 4.0159),
    (139.0929, 3.733955, None),  # 30
    (0.0, 2.908821, None),
    (-139.0929, 4.360447, 4.0159),
    (-44.92244, 0.6654, None),
    (11.20902, 4.126468, 4.0159),
    (7.2009, 1.462381, None),  # 35
    (0.0, 26.75623, 2.5102),
    (38.99154, 0.4084151, None),
    (76.21524, 3.0, 4.0159),
    (-36.02228, 5.451467, None),
    (0.0, 1.0, 1.6239),  # 40
    (0.0, 4.0, None),
    (0.0, 1.016, 3.4223),
    (0.0, 1.7272, None),
    (0.0, 0.508, 1.6239),
    (0.0, 26.162, None),  # 45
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
