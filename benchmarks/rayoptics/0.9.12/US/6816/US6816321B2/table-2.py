"""US6816321B2/table-2: stereo microscope zoom lens, 11 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), D1, D2, D3
    1: (27.0, 43.98, 5.12, 49.25),
    2: (27.0, 7.94, 84.85, 5.56),
}


def rows(D1, D2, D3):
    """Radius (0 is flat), thickness, index."""
    return [
        (95.6, 9.17, 1.497),  # 1
        (-40.6, 2.0, 1.744),
        (-308.35, 0.1, None),
        (72.31, 4.09, 1.497),
        (-98.39, D1, None),  # 5
        (-82.59, 1.5, 1.48749),
        (17.46, 2.34, None),
        (-27.87, 1.2, 1.62041),
        (17.84, 2.67, 1.7847),
        (113.74, D2, None),  # 10
        (48.45, 2.31, 1.497),
        (-64.6, 0.1, None),
        (38.96, 5.56, 1.7495),
        (17.14, 2.82, 1.497),
        (-269.15, D3, None),  # 15
        (-33.02, 4.26, 1.6727),
        (-17.55, 3.53, 1.51633),
        (52.77, 10.0, None),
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
    return opm["analysis_results"]["parax_data"]


def beam_ratio(lens):
    """Height of the entering marginal ray divided by that at the last surface."""
    ray = lens.ax_ray
    return abs(float(ray[1][0]) / float(ray[-2][0]))


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"m_{position}"] = beam_ratio(lens)
group = rows(*POSITIONS[1][1:])[0:5]
out["fg1"] = float(build(group, 1.0).fod.fl_obj)
print(json.dumps(out))
