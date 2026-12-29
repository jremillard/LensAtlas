"""US6816321B2/table-1: stereo microscope zoom lens, 11 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), D1, D2, D3
    1: (22.5, 41.59, 5.31, 42.84),
    2: (22.5, 5.51, 78.67, 5.56),
}


def rows(D1, D2, D3):
    """Radius (0 is flat), thickness, index."""
    return [
        (61.31, 4.55, 1.497),  # 1
        (-42.17, 2.0, 1.744),
        (-775.05, 0.1, None),
        (92.37, 3.35, 1.497),
        (-92.37, D1, None),  # 5
        (-42.45, 1.5, 1.48749),
        (23.2, 1.72, None),
        (-57.04, 1.2, 1.62041),
        (12.31, 2.6, 1.7847),
        (30.51, D2, None),  # 10
        (44.65, 2.46, 1.497),
        (-44.65, 0.2, None),
        (26.4, 2.1, 1.7495),
        (13.95, 5.1, 1.497),
        (94.46, D3, None),  # 15
        (-26.6, 2.2, 1.6727),
        (-14.16, 1.2, 1.51633),
        (45.96, 10.0, None),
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
