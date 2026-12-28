"""US12181654B2/example-1: zoom lens, 6 elements, 0.569 to 0.551 mm, f/3.12 to 3.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, object distance, d4, d6
    1: (0.569, 3.12, 61.0, 20.0, 0.26, 0.595),
    2: (0.551, 3.11, None, 3.15, 0.4395, 0.4155),
}


def rows(d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.167, 1.88815),  # 1
        (0.6092, 0.4, None),
        (0.0, 0.445, 1.49557),
        (0.0, d4, None),
        (-0.8679, 0.378, 1.51825),  # 5
        (-0.85, d6, None),
        (0.0, 0.01, None),  # 7: stop
        (1.9327, 0.958, 1.58482),
        (-3.9801, 0.274, None),
        (1.612, 0.953, 1.49846),  # 10
        (-1.1339, 0.223, 1.97189),
        (-4.3605, 0.802, None),
        (1.2968, 0.7, 1.51825),
        (0.0, 0.4, 1.507),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl / 1.507
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
