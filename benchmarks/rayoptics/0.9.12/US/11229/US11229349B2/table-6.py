"""US11229349B2/table-6: zoom lens, 10 elements, 41.158 to 77.548 mm, f/13.72 to 25.85. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d14
    1: (41.158, 13.72, 15.013, 1.922, 24.236, 17.4),
    2: (56.997, 18.999, 10.59, 9.924, 22.607, 11.027),
    3: (77.548, 25.849, 7.712, 15.232, 25.282, 3.044),
}


def rows(d4, d9, d14):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 6.852, None),  # 1: stop
        (23.278, 0.8, (1.8467, 23.78)),
        (19.0, 1.949, (1.497, 81.61)),
        (-49.084, d4, None),
        (-112.313, 1.0, (1.8348, 42.72)),  # 5
        (46.171, 1.906, None),
        (-10.095, 1.5, (1.8061, 33.27)),
        (48.626, 4.298, (1.7408, 27.76)),
        (-13.729, d9, None),
        (99.898, 5.752, (1.497, 81.61)),  # 10
        (-32.513, 0.2, None),
        (34.34, 7.321, (1.497, 81.61)),
        (-34.801, 1.5, (1.8467, 23.78)),
        (-85.464, d14, None),
        (-27.869, 3.373, (1.8467, 23.78)),  # 15
        (-15.115, 1.5, (1.7234, 37.99)),
        (102.739, 11.47, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
