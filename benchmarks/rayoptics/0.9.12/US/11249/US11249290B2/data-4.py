"""US11249290B2/data-4: zoom lens, 12 elements, 13.93 to 48.5 mm, f/5.6 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d20
    1: (13.93, 5.6, 12.15, 0.6, 11.83, 9.49, 2.41),
    2: (48.5, 6.3, 3.54, 11.68, 0.75, 3.0, 8.91),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.738, 0.92, (1.60311, 60.6)),  # 1
        (46.884, 0.15, None),
        (14.448, 0.45, (1.85478, 24.8)),
        (10.573, 1.63, (1.48749, 70.2)),
        (217.638, d5, None),  # 5
        (218.923, 0.4, (1.7725, 49.6)),
        (12.813, 0.84, None),
        (-9.498, 0.4, (1.7725, 49.6)),
        (90.407, 0.94, (1.95906, 17.5)),
        (-27.553, d10, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (17.92, 1.74, (1.60311, 60.6)),
        (-6.487, 0.4, (2.001, 29.1)),
        (-12.55, 0.2, None),
        (30.857, 1.03, (1.48749, 70.2)),  # 15
        (-26.736, d16, None),
        (20.745, 1.41, (1.53172, 48.8)),
        (-9.069, 1.46, None),
        (-6.37, 0.4, (1.6968, 55.5)),
        (13.959, d20, None),  # 20
        (-15.0, 0.5, (1.48749, 70.2)),
        (-20.0, 1.0, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
