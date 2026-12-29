"""US6816321B2/table-4: stereo microscope zoom lens, 11 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), D1, D2, D3
    1: (22.5, 44.01, 5.11, 48.67),
    2: (22.5, 5.4, 86.89, 5.5),
}


def rows(D1, D2, D3):
    """Radius (0 is flat), thickness, index."""
    return [
        (70.76, 4.39, 1.497),  # 1
        (-42.39, 2.0, 1.744),
        (-478.21, 0.1, None),
        (78.22, 3.37, 1.497),
        (-104.35, D1, None),  # 5
        (-133.05, 1.5, 1.48749),
        (15.41, 3.22, None),
        (-26.68, 1.2, 1.62041),
        (15.9, 2.7, 1.7847),
        (79.38, D2, None),  # 10
        (46.72, 4.4, 1.497),
        (-75.42, 0.1, None),
        (37.82, 3.2, 1.7495),
        (17.47, 2.9, 1.497),
        (-126.8, D3, None),  # 15
        (-32.81, 1.94, 1.6727),
        (-16.8, 1.2, 1.51633),
        (47.26, 10.0, None),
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
