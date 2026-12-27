"""US9726869B2/example-1: zoom lens, 20 elements, 71.4 to 194 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d15, d18, d36
    1: (71.4, 4.1, 17.4, 2.435, 25.093, 15.877, 63.691882),
    2: (135.0, 4.1, None, 27.748, 13.529, 2.127, 63.693431),
    3: (194.0, 4.1, None, 37.096, 1.423, 4.886, 63.69168),
}


def rows(d7, d15, d18, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.3879, 3.25, (1.48749, 70.31)),  # 1
        (399.4846, 16.2331, None),
        (151.1551, 2.0, (1.90366, 31.27)),
        (77.336, 6.2, (1.49782, 82.57)),
        (-417.8459, 0.1, None),  # 5
        (72.3229, 5.2, (1.49782, 82.57)),
        (810.3397, d7, None),
        (-398.4538, 1.3, (1.83481, 42.73)),
        (49.6681, 3.9, None),
        (-83.0944, 1.25, (1.618, 63.34)),  # 10
        (54.611, 2.55, (1.84666, 23.8)),
        (399.854, 1.45, None),
        (-70.8083, 1.25, (1.72916, 54.61)),
        (84.023, 2.15, (1.84666, 23.8)),
        (0.0, d15, None),  # 15
        (204.9027, 5.2, (1.717, 47.98)),
        (-32.631, 1.4, (1.90366, 31.27)),
        (-73.679, d18, None),
        (0.0, 0.4, None),  # 19: stop
        (49.2393, 3.75, (1.7725, 49.62)),  # 20
        (0.0, 0.3, None),
        (35.5052, 4.9, (1.49782, 82.57)),
        (-162.241, 1.85, (1.90366, 31.27)),
        (41.994, 14.35, None),
        (0.0, 0.5, None),  # 25
        (85.3575, 4.0, (1.80518, 25.45)),
        (-47.552, 1.2, (1.60311, 60.69)),
        (54.4401, 4.0, None),
        (-254.0256, 1.2, (2.00069, 25.46)),
        (63.7889, 3.9, None),  # 30
        (81.7216, 4.0, (1.58913, 61.22)),
        (-81.7216, 0.7, None),
        (77.7312, 4.2, (1.71999, 50.27)),
        (-77.7312, 6.5, None),
        (-41.7728, 2.0, (1.834, 37.18)),  # 35
        (-200.4805, d36, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
