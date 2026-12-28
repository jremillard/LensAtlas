"""US10898061B2/example-2: zoom lens, 8 elements, 1 to 1.39 mm, f/8.1 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d14, d19
    1: (1.0, 8.1, 70.1, 10.02, 1.221, 0.929, -0.000006),
    2: (1.39, 10.0, 40.0, 1.87, 0.07, 2.08, -0.000321),
}


def rows(d6, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.35, (1.883, 40.8)),  # 1
        (1.372, 0.619, None),
        (-1.251, 0.613, (1.80611, 40.7)),
        (-1.565, 0.044, None),
        (1.328, 0.321, (1.7495, 35.3)),  # 5
        (1.571, d6, None),
        (0.0, 0.07, None),  # 7: stop
        (2.643, 0.263, (1.95906, 17.5)),
        (2.469, 0.044, None),
        (1.22, 0.404, (1.883, 40.8)),  # 10
        (1.202, 0.302, None),
        (24.692, 0.263, (1.84666, 23.8)),
        (1.338, 0.547, (1.7725, 49.6)),
        (-1.535, d14, None),
        (3.81, 0.35, (1.72916, 54.7)),  # 15
        (9.976, 0.47, None),
        (0.0, 0.876, (1.51407, 73.4)),
        (0.0, 0.263, (1.51, 63)),
        (0.0, d19, None),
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
