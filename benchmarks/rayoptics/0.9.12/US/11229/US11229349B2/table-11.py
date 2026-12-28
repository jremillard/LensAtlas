"""US11229349B2/table-11: zoom lens, 9 elements, 41.197 to 77.501 mm, f/11.44 to 21.53. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12
    1: (41.197, 11.444, 14.837, 2.183, 25.631, 15.078),
    2: (57.04, 15.845, 10.55, 9.497, 23.217, 10.178),
    3: (77.501, 21.528, 7.716, 14.873, 24.709, 3.31),
}


def rows(d4, d7, d12):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 6.852, None),  # 1: stop
        (21.319, 0.5, (1.8467, 23.78)),
        (16.922, 2.047, (1.497, 81.61)),
        (-55.92, d4, None),
        (-22.209, 1.0, (1.8348, 42.72)),  # 5
        (13.561, 3.284, (1.7618, 26.61)),
        (2008.731, d7, None),
        (0.0, 5.203, (1.623, 58.12)),
        (-30.09, 0.2, None),
        (44.482, 8.56, (1.7433, 49.22)),  # 10
        (-24.54, 1.5, (1.8467, 23.78)),
        (-101.496, d12, None),
        (-24.067, 4.045, (1.8467, 23.78)),
        (-12.98, 1.5, (1.7205, 34.71)),
        (78.037, 11.624, None),  # 15
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
