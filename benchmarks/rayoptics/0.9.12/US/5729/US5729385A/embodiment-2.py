"""US5729385A/embodiment-2: relay lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 1.0

ROWS = [  # radius (0 is flat), thickness, index
    (41.314, 3.52, 1.48749),  # 1
    (-367.18, 1.2, None),
    (163.098, 3.7, 1.48749),
    (-49.09, 3.15, 1.69895),
    (-197.059, 16.13, None),  # 5
    (-95.011, 2.5, 1.84666),
    (-34.138, 1.8, 1.72916),
    (39.369, 10.0, None),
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
print(json.dumps(out))
