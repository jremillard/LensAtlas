"""US12742953B2/example-1: zoom lens, 17 elements, 203 to 776 mm, f/6.42 to 9.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d22, d26, d29
    1: (203.0, 6.42, 6.08, 39.49, 43.89, 46.32, 21.38, 26.74, 37.98),
    2: (390.84, 7.3, 3.17, 98.84, 32.37, 45.47, 12.89, 23.95, 61.62),
    3: (776.0, 9.18, 1.6, 129.47, 3.29, 47.31, 3.01, 26.42, 96.27),
}


def rows(d5, d10, d19, d22, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (208.14, 8.3, (1.48749, 70.2)),  # 1
        (-575.227, 39.2, None),
        (117.4, 11.35, (1.497, 81.5)),
        (-270.733, 2.7, (1.6134, 44.3)),
        (154.413, d5, None),  # 5
        (-1313.396, 3.5, (1.80518, 25.4)),
        (-65.332, 1.4, (1.7725, 49.6)),
        (114.681, 2.08, None),
        (-137.293, 1.4, (1.83481, 42.7)),
        (893.658, d10, None),  # 10
        (48.839, 8.05, (1.497, 81.5)),
        (-79.168, 0.55, None),
        (301.466, 1.35, (1.7725, 49.6)),
        (27.972, 5.77, (1.54072, 47.2)),
        (776.993, 0.48, None),  # 15
        (93.677, 6.14, (1.51823, 58.9)),
        (-33.663, 1.3, (1.7725, 49.6)),
        (-558.826, 6.04, None),
        (0.0, d19, None),  # 19: stop
        (71.179, 1.3, (2.00069, 25.5)),  # 20
        (35.239, 4.65, (1.6134, 44.3)),
        (-67.501, d22, None),
        (112.661, 2.56, (1.51742, 52.4)),
        (-88.341, 1.22, None),
        (-100.206, 0.9, (1.59522, 67.7)),  # 25
        (29.728, d26, None),
        (-43.8, 1.3, (1.497, 81.5)),
        (43.8, 4.3, (1.72047, 34.7)),
        (-576.993, d29, None),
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
