"""US11484187B2/example-4: zoom lens, 9 elements, 1.03 to 1.16 mm, f/5.39 to 5.82. RayOptics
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
    1: (1.03, 5.39, 45.4, 11.5, 0.23, 0.547),
    2: (1.16, 5.82, 33.15, 3.25, 0.52, 0.257),
}


def rows(d7, d12):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.8299, 0.473, None),
        (-3.5356, 0.3, 2.01169),
        (1.3737, 0.7, 1.75844),
        (-1.8531, 0.06, None),  # 5
        (2.312, 0.75, 1.88815),
        (-2.6375, d7, None),
        (-4.9521, 0.498, 2.01169),
        (0.0, 0.0, None),
        (0.0, 0.03, None),  # 10: stop
        (0.0, 0.4, 2.01169),
        (1.8571, d12, None),
        (2.4588, 0.633, 1.88815),
        (-4.6447, 0.06, None),
        (1.7303, 0.745, 1.69979),  # 15
        (-1.2308, 0.3, 2.01169),
        (8.1714, 0.1, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.197, None),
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
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
