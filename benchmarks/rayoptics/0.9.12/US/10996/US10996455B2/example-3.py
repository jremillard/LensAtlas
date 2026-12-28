"""US10996455B2/example-3: zoom lens, 10 elements, 1.049 to 1.334 mm, f/3.62 to 3.96. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d9, d10, d13
    1: (1.049, 3.615, 80.1, 26.35, 0.9606, 0.1884, 0.3962, 0.6377),
    2: (1.334, 3.956, None, 2.55, 0.0697, 1.0793, 0.7026, 0.3313),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.383, 1.88815),  # 1
        (1.317, 1.176, None),
        (-7.4132, 0.797, 1.51825),
        (-2.3089, 0.374, None),
        (-1.9522, 0.542, 1.72733),  # 5
        (11.8496, 0.723, 1.77621),
        (-2.5443, d7, None),
        (2.981, 0.718, 1.59667),
        (-24.2805, d9, None),
        (0.0, d10, None),  # 10: stop
        (-5.8402, 0.44, 1.70442),
        (25.1198, 0.4585, 1.48915),
        (2.9224, d13, None),
        (3.8937, 0.766, 1.77621),
        (-17.1962, 0.032, None),  # 15
        (2.6593, 1.358, 1.69979),
        (-2.7452, 0.4785, 1.97189),
        (88.9617, 0.382, None),
        (0.0, 0.45, 1.51825),
        (0.0, 0.6586, None),  # 20
        (0.0, 0.55, 1.56606),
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
    out[f"f_{position}"] = first_order(lens).efl / 1.56606
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
