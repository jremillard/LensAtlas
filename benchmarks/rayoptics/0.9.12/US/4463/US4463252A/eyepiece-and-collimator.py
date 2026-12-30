"""Night vision goggle eyepiece, 12 elements, 26.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.555809, 4.1, 1.59142),  # 1
    (-10.947386, 0.980942, 1.76167),
    (-26.213006, 0.39238, None),
    (19.12631, 5.5, 1.71616),
    (55.321973, 12.453708, None),  # 5
    (0.0, 14.0, None),
    (-26.213006, 3.0, 1.60994),
    (-13.309553, 0.7, None),
    (26.213006, 0.981, 1.76167),
    (10.947386, 4.1, 1.59142),  # 10
    (-30.555809, 12.0, None),
    (36.321371, 4.6, 1.5783),
    (-35.508841, 1.9494, 1.9494),
    (399.999996, 0.475, None),
    (21.462911, 6.5, 1.60994),  # 15
    (40.817992, 1.71, 1.71),
    (122.38404, 11.6, None),
    (23.317088, 5.1, 1.62286),
    (-76.405867, 1.82, None),
    (-25.679215, 1.5, 1.5),  # 20
    (67.006164, 6.009971, None),
    (-14.388489, 0.0, None),  # 22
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
