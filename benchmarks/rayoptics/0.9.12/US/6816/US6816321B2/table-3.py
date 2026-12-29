"""US6816321B2/table-3: stereo microscope zoom lens, 11 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), D1, D2, D3
    1: (27.0, 49.35, 5.26, 50.13),
    2: (27.0, 9.02, 88.89, 6.83),
}


def rows(D1, D2, D3):
    """Radius (0 is flat), thickness, index."""
    return [
        (102.52, 5.07, 1.497),  # 1
        (-42.42, 2.0, 1.744),
        (-312.91, 0.1, None),
        (76.5, 4.05, 1.497),
        (-102.65, D1, None),  # 5
        (-46.18, 1.5, 1.48749),
        (20.39, 1.96, None),
        (-46.61, 1.2, 1.62041),
        (13.6, 2.67, 1.7847),
        (40.59, D2, None),  # 10
        (44.2, 2.35, 1.497),
        (-58.28, 0.1, None),
        (32.66, 5.13, 1.7495),
        (15.09, 2.99, 1.497),
        (437.12, D3, None),  # 15
        (-29.87, 4.95, 1.6727),
        (-15.67, 1.2, 1.51633),
        (43.26, 10.0, None),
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
