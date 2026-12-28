"""US10996455B2/example-5: zoom lens, 9 elements, 1.038 to 1.339 mm, f/3.64 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d9, d10, d12
    1: (1.038, 3.643, 76.4, 28.5, 0.9783, 0.2371, 0.41, 0.6329),
    2: (1.339, 4.002, None, 2.65, 0.1185, 1.0969, 0.6936, 0.3493),
}


def rows(d7, d9, d10, d12):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.383, 1.88815),  # 1
        (1.3455, 1.162, None),
        (-5.3608, 0.797, 1.51825),
        (-2.5651, 0.375, None),
        (-2.1661, 0.542, 1.72733),  # 5
        (3.6031, 0.871, 1.77621),
        (-2.6936, d7, None),
        (2.9415, 0.718, 1.59667),
        (-27.8209, d9, None),
        (0.0, d10, None),  # 10: stop
        (-2.8799, 0.901, 1.48915),
        (2.9507, d12, None),
        (3.5161, 0.766, 1.77621),
        (-10.2894, 0.031, None),
        (3.4931, 1.447, 1.69979),  # 15
        (-2.0392, 0.478, 1.97189),
        (-13.4569, 0.082, None),
        (0.0, 0.45, 1.51825),
        (0.0, 0.48, None),
        (0.0, 1.0, 1.51825),  # 20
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
