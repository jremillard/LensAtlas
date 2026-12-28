"""US10571651B2/data-1: zoom lens, 12 elements, 51.4 to 50.3 mm, f/2.88 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d10, d22
    1: (51.4, 2.88, 33.2, 1e10, 1.01, 7.61, 55.96),
    2: (50.3, 4.0, 33.2, 94.302, 6.84, 1.78, 81.07),
}


def rows(d6, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.017, 2.6, (1.5927, 35.3)),  # 1
        (24.876, 13.45, None),
        (-140.44, 2.2, (1.5927, 35.3)),
        (46.402, 5.97, None),
        (49.736, 9.35, (1.7495, 35.3)),  # 5
        (-124.558, d6, None),
        (71.41, 2.0, (1.65412, 39.7)),
        (28.981, 6.9, None),
        (33.591, 5.0, (1.85478, 24.8)),
        (83.69, d10, None),  # 10
        (79.836, 8.4, (1.497, 81.5)),
        (-25.138, 1.9, (1.8, 29.8)),
        (-37.507, 0.2, None),
        (40.0, 7.2, (1.618, 63.4)),
        (-40.0, 1.3, (1.65412, 39.7)),  # 15
        (30.497, 4.44, None),
        (0.0, 6.53, None),  # 17: stop
        (-19.525, 1.2, (1.95375, 32.3)),
        (139.306, 5.5, (1.497, 81.5)),
        (-20.756, 0.4, None),  # 20
        (-477.536, 4.3, (2.001, 29.1)),
        (-43.8, d22, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
