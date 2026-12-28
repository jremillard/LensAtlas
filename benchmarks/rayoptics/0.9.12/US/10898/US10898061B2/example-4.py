"""US10898061B2/example-4: zoom lens, 8 elements, 1 to 1.34 mm, f/6.1 to 7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d13, d18
    1: (1.0, 6.1, 67.9, 10.06, 1.161, 1.047, 0.019237),
    2: (1.34, 7.4, 41.1, 1.89, 0.12, 2.088, 0.019539),
}


def rows(d6, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.356, (1.883, 40.8)),  # 1
        (1.3, 0.6, None),
        (-1.311, 0.552, (1.84666, 23.8)),
        (-1.597, 0.089, None),
        (1.315, 0.379, (1.7725, 49.6)),  # 5
        (1.585, d6, None),
        (0.0, 0.082, None),  # 7: stop
        (2.67, 0.267, (1.883, 40.8)),
        (1.871, 0.623, (1.84666, 23.8)),
        (2.907, 0.096, None),  # 10
        (-12.488, 0.267, (1.84666, 23.8)),
        (1.288, 0.531, (1.7725, 49.6)),
        (-1.322, d13, None),
        (4.647, 0.445, (1.72916, 54.7)),
        (14.634, 0.429, None),  # 15
        (0.0, 1.0, (1.51407, 73.4)),
        (0.0, 0.2, (1.51, 63)),
        (0.0, d18, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
