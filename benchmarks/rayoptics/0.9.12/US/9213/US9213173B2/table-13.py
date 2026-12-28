"""US9213173B2/table-13: zoom lens, 13 elements, 92.7 to 174.6 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18, d23
    1: (92.7, 4.6, 16.9, 50.79, 4.75, 28.47, 94.19672),
    2: (125.0, 4.6, 12.5, 26.77, 14.29, 18.93, 103.732274),
    3: (174.6, 4.6, 8.9, 9.43, 26.99, 6.23, 116.438805),
}


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (233.227, 2.0, (1.7725, 49.6)),  # 1
        (55.967, 9.31, None),
        (-1741.087, 2.0, (1.618, 63.4)),
        (131.615, 0.2, None),
        (69.429, 5.75, (1.80518, 25.4)),  # 5
        (150.627, d6, None),
        (179.177, 2.0, (1.8, 29.9)),
        (52.811, 9.9, (1.6968, 55.5)),
        (-143.444, 0.1, None),
        (48.133, 7.1, (1.618, 63.4)),  # 10
        (112.834, 5.81, None),
        (45.585, 2.0, (1.65844, 50.9)),
        (23.718, 10.0, (1.497, 81.6)),
        (45.752, d14, None),
        (0.0, 10.05, None),  # 15: stop
        (-87.532, 5.0, (1.8061, 33.3)),
        (-24.997, 2.0, (1.72916, 54.7)),
        (73.31, d18, None),
        (-690.221, 4.78, (1.497, 81.6)),
        (-67.844, 0.1, None),  # 20
        (90.741, 7.96, (1.618, 63.4)),
        (-38.978, 1.8, (1.673, 38.2)),
        (-1261.634, d23, None),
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
