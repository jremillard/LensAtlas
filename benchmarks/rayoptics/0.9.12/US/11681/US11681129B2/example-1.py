"""US11681129B2/example-1: zoom lens, 8 elements, 2.9 to 6.94 mm, f/2.16 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d16
    1: (2.9, 2.16, 48.22, 10.94, 5.39),
    2: (4.92, 2.57, 33.37, 4.15, 7.88),
    3: (6.94, 3.0, 25.01, 1.33, 10.37),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.72, 0.9, (1.90366, 31.3)),  # 1
        (5.046, 3.61, None),
        (-18.634, 0.6, (1.6968, 55.5)),
        (11.881, 0.41, None),
        (11.012, 2.2, (1.95906, 17.5)),  # 5
        (95.453, d6, None),
        (0.0, 0.1, None),  # 7: stop
        (13.572, 2.47, (1.497, 81.5)),
        (-5.238, 0.5, (1.84666, 23.8)),
        (-9.8, 0.1, None),  # 10
        (5.872, 3.46, (1.80518, 25.4)),
        (4.44, 0.34, None),
        (8.079, 2.43, (1.59522, 67.7)),
        (-4.394, 0.15, None),
        (-3.962, 0.5, (1.9165, 31.6)),  # 15
        (-7.303, d16, None),
        (0.0, 0.5, (1.52, 61.4)),
        (0.0, 0.36, None),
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
