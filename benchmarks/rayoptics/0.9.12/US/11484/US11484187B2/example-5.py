"""US11484187B2/example-5: zoom lens, 9 elements, 0.98 to 1.14 mm, f/5.33 to 5.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d12
    1: (0.98, 5.33, 53.65, 11.5, 0.25, 0.549),
    2: (1.14, 5.82, 36.9, 3.25, 0.527, 0.272),
}


def rows(d7, d12):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.5874, 0.552, None),
        (-0.8605, 0.393, 2.01169),
        (-1.0217, 0.06, None),
        (2.0638, 0.7, 1.82017),  # 5
        (-0.92, 0.3, 1.85504),
        (-1.8345, d7, None),
        (-3.3916, 0.459, 1.88815),
        (0.0, 0.0, None),
        (0.0, 0.03, None),  # 10: stop
        (13.6515, 0.599, 2.01169),
        (1.6354, d12, None),
        (2.5409, 0.675, 1.88815),
        (-7.4142, 0.1, None),
        (1.8079, 0.93, 1.69979),  # 15
        (-1.286, 0.3, 2.01169),
        (-13.7738, 0.1, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.283, None),
        (0.0, 0.6, 1.51825),  # 20
        (0.0, 0.02, 1.515),
        (0.0, 0.5, 1.6135),
        (0.0, 0.0, None),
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
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
