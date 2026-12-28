"""US12704705B2/example-1: microscope objective, 17 elements, 3 mm, NA 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d7, d10, d13, d20, d28, d29
    1: (7.2069, 8.0, 5.0, 1.5, 1.5, 0.2998, 1.5),
    2: (7.2069, 8.15, 4.85, 1.5, 1.5, 0.2998, 1.5),
    3: (7.2341, 7.95, 5.05, 1.1, 1.9, 0.2587, 1.55),
}


def rows(d7, d10, d13, d20, d28, d29):
    """Radius (0 is flat), thickness, index."""
    return [
        (7.030925, 3.0, 1.808095),  # 1
        (8.191009, 2.0, 1.658441),
        (4.548629, 2.0, None),
        (-6.384699, 3.0, 1.834),
        (-35.074601, d7, None),  # 5
        (0.0, 1.5, 1.740769),
        (-30.0, 1.5, 1.740999),
        (0.0, d10, None),
        (-103.701768, 1.0, 1.749504),
        (66.391333, 4.0, 1.433849),  # 10
        (-14.754377, d13, None),
        (81.574927, 5.0, 1.433849),
        (-12.066221, 1.0, 1.654115),
        (-38.717649, 0.3, None),
        (19.406258, 5.0, 1.433849),  # 15
        (-20.266939, 1.0, 1.613397),
        (12.458859, 5.0, 1.433849),
        (-65.806008, d20, None),
        (13.730482, 6.0, 1.433849),
        (-22.556592, 1.0, 1.595509),  # 20
        (-40.827426, 0.3, None),
        (8.164684, 3.5, 1.834),
        (9.252856, 0.3, None),
        (5.444674, 4.0, 1.882997),
        (6.4851, 0.7484, 1.45846),  # 25
        (0.0, d28, 1.43906),
        (0.0, d29, 1.59048),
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
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    if position in (1,):  # printed only there
        out[f"f_{position}"] = float(lens.fl_obj)
print(json.dumps(out))
