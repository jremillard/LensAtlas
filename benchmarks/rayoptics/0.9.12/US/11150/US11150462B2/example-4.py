"""US11150462B2/example-4: zoom lens, 8 elements, 1 to 1.025 mm, f/3.81 to 3.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d10, d12, d17
    1: (1.0, 3.81, 67.3, 27.5, 0.034, 1.012, 0.000182),
    2: (1.025, 3.94, None, 9.1, 0.497, 0.56, -0.000309),
}


def rows(d10, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.395, 1.88815),  # 1
        (1.408, 0.85, None),
        (0.0, 0.635, 1.49557),
        (0.0, 0.3, None),
        (-4.017, 0.492, 1.51825),  # 5
        (-21.659, 2.784, 1.88815),
        (-3.554, 0.052, None),
        (2.623, 0.779, 1.48915),
        (6.603, 0.299, None),
        (0.0, d10, None),  # 10: stop
        (3.03, 0.475, 1.85504),
        (2.132, d12, None),
        (3.312, 1.448, 1.77621),
        (-2.363, 0.501, 1.93429),
        (-18.495, 0.638, None),  # 15
        (2.855, 2.08, 1.51825),
        (0.0, d17, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
