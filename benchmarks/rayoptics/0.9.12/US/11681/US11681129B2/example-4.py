"""US11681129B2/example-4: zoom lens, 9 elements, 3.42 to 8.56 mm, f/2.27 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d18
    1: (3.42, 2.27, 43.43, 11.07, 5.33),
    2: (5.99, 2.86, 28.41, 4.02, 8.34),
    3: (8.56, 3.5, 20.74, 1.2, 11.35),
}


def rows(d6, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.31, 0.6, (1.90366, 31.3)),  # 1
        (5.881, 2.41, None),
        (-25.859, 0.5, (1.6968, 55.5)),
        (11.897, 0.86, None),
        (12.166, 1.76, (1.92286, 18.9)),  # 5
        (240.196, d6, None),
        (0.0, 0.1, None),  # 7: stop
        (10.211, 1.98, (1.497, 81.5)),
        (-12.724, 0.2, None),
        (-7.974, 0.4, (1.6727, 32.1)),  # 10
        (-21.519, 0.72, None),
        (9.888, 1.8, (1.497, 81.5)),
        (-19.716, 0.15, None),
        (7.197, 2.47, (1.84666, 23.8)),
        (4.497, 0.34, None),  # 15
        (10.251, 2.5, (1.62041, 60.3)),
        (-3.748, 0.5, (1.90525, 35)),
        (-11.434, d18, None),
        (0.0, 0.8, (1.52, 61.4)),
        (0.0, 0.36, None),  # 20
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
