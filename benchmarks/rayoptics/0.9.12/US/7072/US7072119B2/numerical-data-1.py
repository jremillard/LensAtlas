"""US7072119B2/numerical-data-1: microscope zoom lens, 15 elements, 54 to 864 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d10, d13, d18
    1: (2.6998, 0.367, 25.963, 36.01, 0.498),
    2: (18.0, 20.459, 5.871, 21.627, 14.881),
    3: (43.181, 24.018, 2.313, 4.948, 31.56),
}


def rows(d5, d10, d13, d18):
    """Radius (0 is flat), thickness, index."""
    return [
        (67.1073, 4.15, 1.497),  # 1
        (-48.4555, 2.0, 1.71736),
        (-182.742, 0.25, None),
        (42.6536, 2.9, 1.56907),
        (0.0, d5, None),  # 5
        (24.9018, 4.05, 1.76182),
        (-27.9083, 1.5, 1.72916),
        (15.5066, 2.0814, None),
        (-37.4483, 1.8, 1.755),
        (33.1991, d10, None),  # 10
        (-23.7456, 1.83, 1.7847),
        (103.6318, 1.0, None),
        (0.0, d13, None),
        (162.471, 2.6, 1.603),
        (-42.4593, 0.2, None),  # 15
        (47.3698, 1.6, 1.834),
        (24.9751, 3.1, 1.497),
        (-53.5454, d18, None),
        (-55.8574, 1.6, 1.7552),
        (-31.8024, 1.5, 1.741),  # 20
        (746.0709, 30.0, None),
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
