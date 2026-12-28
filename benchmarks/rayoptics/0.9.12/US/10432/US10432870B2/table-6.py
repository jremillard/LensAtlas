"""US10432870B2/table-6: zoom lens, 23 elements, 154.326 to 582.562 mm, f/5.15 to 6.49. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d5, d10, d17, d21, d24
    1: (154.326, 5.15, 7.949, 3.468, 74.585, 20.198, 2.152, 35.565),
    2: (299.822, 5.82, 4.073, 90.719, 28.43, 6.247, 15.808, 21.908),
    3: (582.562, 6.489, 2.084, 153.164, 1.0, 10.025, 4.234, 33.483),
}


def rows(d5, d10, d17, d21, d24):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (256.5497, 3.0, (1.80611, 40.73)),  # 1
        (124.5062, 8.94, (1.497, 81.61)),
        (783.4998, 0.3, None),
        (144.4673, 9.355, (1.497, 81.61)),
        (-2668.046, d5, None),  # 5
        (-261.2284, 2.0, (1.72916, 54.67)),
        (102.7619, 4.067, None),
        (-81.6283, 2.0, (1.72916, 54.67)),
        (161.8564, 3.979, (1.84666, 23.78)),
        (-217.0615, d10, None),  # 10
        (213.6568, 7.24, (1.59282, 68.62)),
        (-103.7383, 0.3, None),
        (191.5233, 4.516, (1.497, 81.61)),
        (-500.0, 0.3, None),
        (63.934, 9.533, (1.497, 81.61)),  # 15
        (-125.6879, 1.8, (1.90366, 31.31)),
        (341.1838, d17, None),
        (68.7163, 1.5, (1.84666, 23.78)),
        (37.7184, 6.375, (1.62004, 36.3)),
        (8924.3686, 2.017, None),  # 20
        (0.0, d21, None),  # 21: stop
        (-822.1021, 3.62, (1.84666, 23.78)),
        (-67.5322, 1.0, (1.744, 44.9)),
        (55.2443, d24, None),
        (-120.9184, 1.0, (1.92286, 20.88)),  # 25
        (52.9129, 3.872, (1.64769, 33.84)),
        (-33.6359, 1.006, None),
        (-260.4458, 3.114, (1.72825, 28.32)),
        (-31.1805, 1.0, (1.72916, 54.67)),
        (35.2348, 1.937, None),  # 30
        (37.1706, 5.389, (1.62004, 36.3)),
        (-21.3502, 1.0, (1.8919, 37.13)),
        (49.3011, 0.3, None),
        (34.1759, 3.514, (1.62004, 36.3)),
        (927.5071, 22.839, None),  # 35
        (42.0618, 5.075, (1.62004, 36.3)),
        (-614.7783, 13.959, None),
        (-37.4789, 1.5, (1.95375, 32.32)),
        (-208.7708, 24.035, None),
        (0.0, 2.5, (1.5168, 64.2)),  # 40
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
