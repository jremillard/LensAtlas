"""US11640048B2/example-2: zoom lens, 14 elements, 103.01 to 388.5 mm, f/5 to 7.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d25
    1: (103.01, 5.0, 11.86, 6.47, 30.69, 28.18, 26.16, 45.82),
    2: (200.0, 6.45, 6.17, 42.44, 16.51, 17.62, 17.76, 78.95),
    3: (388.5, 7.1, 3.19, 84.47, 4.6, 11.27, 2.32, 112.66),
}


def rows(d5, d8, d14, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.669, 5.79, (1.48749, 70.2)),  # 1
        (463.451, 7.39, None),
        (100.246, 2.4, (1.804, 46.5)),
        (46.951, 7.86, (1.497, 81.5)),
        (351.536, d5, None),  # 5
        (-112.275, 1.28, (1.734, 51.5)),
        (24.869, 3.02, (1.90366, 31.3)),
        (52.139, d8, None),
        (-182.78, 1.29, (1.91082, 35.3)),
        (34.15, 4.91, (1.497, 81.5)),  # 10
        (-73.207, 0.19, None),
        (43.583, 3.52, (1.76182, 26.5)),
        (-1301.014, 1.97, None),
        (0.0, d14, None),  # 14: stop
        (-81.734, 1.2, (1.8, 29.8)),  # 15
        (46.53, 6.81, (1.51823, 58.9)),
        (-38.903, 0.19, None),
        (62.953, 3.06, (1.7725, 49.6)),
        (-283.794, d19, None),
        (-131.11, 1.3, (1.48749, 70.2)),  # 20
        (54.266, 4.45, None),
        (1243.863, 2.72, (1.7552, 27.5)),
        (-60.113, 10.02, None),
        (-59.709, 1.3, (1.804, 46.5)),
        (155.743, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
