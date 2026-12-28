"""US9213173B2/table-1: zoom lens, 14 elements, 82.4 to 156 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d26
    1: (82.4, 4.6, 18.7, 74.07, 5.0, 39.42, 86.574868),
    2: (105.0, 4.6, 14.7, 42.79, 11.98, 32.45, 93.542918),
    3: (156.0, 4.6, 10.0, 7.08, 27.26, 17.16, 108.849105),
}


def rows(d6, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.459, 2.5, (1.72916, 54.7)),  # 1
        (45.551, 9.77, None),
        (-397.295, 2.5, (1.62041, 60.3)),
        (183.591, 1.0, None),
        (59.958, 5.88, (1.80518, 25.4)),  # 5
        (93.562, d6, None),
        (-1631.149, 6.0, (1.8042, 46.5)),
        (-53.043, 2.0, (1.80518, 25.5)),
        (-126.748, 0.1, None),
        (67.633, 4.1, (1.72916, 54.7)),  # 10
        (218.797, 3.04, None),
        (70.331, 2.0, (1.51742, 52.4)),
        (21.848, 11.3, (1.497, 81.6)),
        (74.206, d14, None),
        (0.0, 2.4, None),  # 15: stop
        (-91.789, 4.4, (1.8061, 40.9)),
        (-41.761, 2.0, (1.60311, 60.7)),
        (58.975, 1.5, None),
        (58.201, 4.0, (1.69895, 30.1)),
        (85.851, d20, None),  # 20
        (-103.96, 4.7, (1.497, 81.6)),
        (-50.226, 0.1, None),
        (103.369, 6.0, (1.48749, 70.4)),
        (-65.913, 0.8, None),
        (-54.24, 2.0, (1.8044, 39.6)),  # 25
        (-154.466, d26, None),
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
