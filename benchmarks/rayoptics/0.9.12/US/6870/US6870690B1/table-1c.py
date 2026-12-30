"""Camera lens that sits inside an infrared lens, 26.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (36.79642, 1.36, 1.62004),  # 1
    (388.6092, 8.5, None),
    (-17.34062, 0.68, 1.48749),
    (16.56215, 6.084034, None),
    (-933.3208, 3.4, 1.58913),  # 5
    (-8.625559, 3.4, 1.78472),
    (-17.53535, 0.1, None),
    (47.34954, 3.0, 1.5168),
    (-22.6334, 1.0, None),
    (0.0, 12.7, 1.5168),  # 10
    (0.0, 23.55, None),  # 11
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
