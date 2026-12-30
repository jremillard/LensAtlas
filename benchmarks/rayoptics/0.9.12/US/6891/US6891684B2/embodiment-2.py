"""Macro lens, f/2.8, 12 elements, to life size, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d13, d18, d22
    1: (1e10, 1.93447, 8.89367, 21.84553, 0.6946, 41.44366),
    2: (100.732, 5.177822, 5.650107, 9.013635, 9.27902, 45.68788),
    3: (52.219, 9.496911, 1.331522, 0.461018, 22.07905, 41.45105),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (66.50498, 2.0, 1.806098),  # 1
        (23.71183, 9.83233, None),
        (94.52845, 4.0, 1.806098),
        (-59.83555, 0.15, None),
        (25.98714, 3.5, 1.696797),  # 5
        (-3741.26955, 1.85, 1.84666),
        (64.68535, d7, None),
        (16401.70439, 1.4, 1.834807),
        (24.14979, 3.72463, None),
        (-26.17439, 1.4, 1.603112),  # 10
        (29.02264, 6.5, 1.785896),
        (-27.53037, d12, None),
        (0.0, d13, None),
        (295.43121, 3.0, 1.603112),
        (-44.27573, 0.15003, None),  # 15
        (52.38671, 5.0, 1.603112),
        (-40.74572, 1.8, 1.84666),
        (1303.01099, d18, None),
        (77.63608, 1.5, 1.719995),
        (25.91181, 2.12469, None),  # 20
        (27.39389, 3.0, 1.717362),
        (39.60108, d22, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
