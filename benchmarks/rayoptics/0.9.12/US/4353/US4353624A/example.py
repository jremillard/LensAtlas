"""US4353624A/example: relay lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 1.0

ROWS = [  # radius (0 is flat), thickness, index
    (-31.329, 1.5, 1.6425),  # 1
    (16.617, 3.0, 1.497),
    (240.41, 10.0, None),
    (695.54, 2.0, 1.56138),
    (48.835, 6.0, 1.48749),  # 5
    (-27.401, 0.5, None),
    (25.499, 6.5, 1.5119),
    (-53.219, 10.5, None),
    (-24.213, 2.5, 1.56013),
    (33.222, 10.0, None),  # 10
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


lens = build(ROWS, EPD)
out = {}
out["m"] = 1 / beam_ratio(lens)
out["fg1"] = float(build(ROWS[0:3], 1.0).fod.fl_obj)
out["fg2"] = float(build(ROWS[3:8], 1.0).fod.fl_obj)
out["fg3"] = float(build(ROWS[8:10], 1.0).fod.fl_obj)
print(json.dumps(out))
