"""US3679286A/table-4: stereo microscope zoom objective, 8 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, object distance, l1, l2, l3
    1: (7.53, 150.65, 4.97, 66.35, 3.24),
    2: (7.53, 150.65, 29.61, 13.31, 31.64),
}


def rows(l1, l2, l3):
    """Radius (0 is flat), thickness, index."""
    return [
        (41.912, 2.5, 1.7243),  # 1
        (20.113, 5.5, 1.5821),
        (-84.93, l1, None),
        (-30.839, 2.5, 1.7685),
        (-15.399, 1.5, 1.5917),  # 5
        (42.963, l2, None),
        (46.007, 1.5, 1.7342),
        (22.01, 3.0, 1.5749),
        (-62.106, l3, None),
        (-95.429, 1.5, 1.5749),  # 10
        (150.205, 1.5, 1.7343),
        (0.0, 172.8, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(float(lens.m))
    out[f"image_{position}"] = float(lens.img_dist)
print(json.dumps(out))
