"""US7072119B2/numerical-data-2: microscope zoom lens, 15 elements, 54 to 648 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d10, d13, d18
    1: (2.7, 0.4, 36.291, 17.386, 0.282),
    2: (18.065, 26.062, 4.634, 11.982, 11.38),
    3: (32.396, 29.523, 0.999, 3.57, 20.267),
}


def rows(d5, d10, d13, d18):
    """Radius (0 is flat), thickness, index."""
    return [
        (78.1429, 3.986, 1.497),  # 1
        (-50.641, 2.0, 1.71736),
        (-177.066, 0.25, None),
        (45.3027, 2.5638, 1.56907),
        (0.0, d5, None),  # 5
        (46.1166, 2.7744, 1.7847),
        (-23.4179, 1.5103, 1.741),
        (21.0177, 1.8346, None),
        (-31.1044, 1.8, 1.755),
        (43.9016, d10, None),  # 10
        (-23.4911, 1.8, 1.7725),
        (2180.678, 2.0345, None),
        (0.0, d13, None),
        (224.1202, 2.1284, 1.56907),
        (-35.8633, 0.2, None),  # 15
        (44.0038, 1.5835, 1.834),
        (22.9718, 3.4756, 1.497),
        (-48.68, d18, None),
        (-78.5752, 1.6, 1.76182),
        (-46.7222, 1.6, 1.72916),  # 20
        (2058.414, 30.0, None),
        (37.966, 3.0, 1.51742),
        (134.562, 2.08, None),
        (31.192, 3.5, 1.48749),
        (340.249, 2.0, 1.58267),  # 25
        (24.76, 22.0, None),
        (0.0, 100.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 65.0, 1.56883),
        (0.0, 53.2061, None),  # 30
        (0.0, 0.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
