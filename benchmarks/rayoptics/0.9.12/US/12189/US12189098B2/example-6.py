"""US12189098B2/example-6: zoom lens, 12 elements, 50.36 to 150 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d21, d23
    1: (50.36, 4.12, 12.1, 1.25, 34.16, 14.0, 14.65),
    2: (94.13, 4.12, 6.41, 20.25, 15.16, 5.92, 22.73),
    3: (150.0, 4.12, 4.01, 32.91, 2.5, 13.69, 14.96),
}


def rows(d6, d11, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (183.897, 2.86, (1.497, 81.5)),  # 1
        (-164.756, 0.2, None),
        (44.535, 4.37, (1.497, 81.5)),
        (327.457, 13.5, None),
        (1448.057, 1.2, (1.85478, 24.8)),  # 5
        (95.116, d6, None),
        (109.04, 1.0, (1.497, 81.5)),
        (26.58, 2.12, None),
        (-35.01, 0.8, (1.83481, 42.7)),
        (51.613, 1.24, (1.95906, 17.5)),  # 10
        (4281.22, d11, None),
        (0.0, 1.99, None),  # 12: stop
        (29.085, 3.58, (1.497, 81.5)),
        (-32.787, 0.19, None),
        (24.189, 4.34, (1.48749, 70.2)),  # 15
        (-21.298, 0.8, (1.90366, 31.3)),
        (113.532, 10.91, None),
        (51.154, 2.43, (1.72825, 28.5)),
        (-29.228, 5.52, None),
        (-18.46, 0.8, (1.7725, 49.6)),  # 20
        (20.506, d21, None),
        (28.397, 3.91, (1.497, 81.5)),
        (-89.54, d23, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
