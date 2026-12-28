"""US11448862B2/embodiment-5: zoom lens, 13 elements, 103.39 to 387.69 mm, f/5.77 to 8.24.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d5, d9, d14, d20, d23, d25
    1: (103.39, 5.77, 11.82, 12.08, 22.83, 35.39, 26.08, 16.38, 13.85),
    2: (196.91, 7.1, 6.27, 48.63, 17.97, 20.84, 14.86, 27.6, 33.27),
    3: (387.69, 8.24, 3.19, 82.08, 2.81, 11.77, 1.71, 40.74, 57.5),
}


def rows(d5, d9, d14, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (136.654, 4.0, (1.497, 81.5)),  # 1
        (-703.912, 0.1, None),
        (86.1, 1.9, (1.90366, 31.3)),
        (60.976, 5.18, (1.497, 81.5)),
        (215.826, d5, None),  # 5
        (0.0, 5.36, None),
        (-109.58, 1.15, (1.8042, 46.5)),
        (26.174, 2.38, (2.00069, 25.5)),
        (58.357, d9, None),
        (0.0, 0.27, None),  # 10: stop
        (42.804, 4.9, (1.497, 81.5)),
        (-25.433, 0.49, None),
        (-25.227, 1.0, (1.83481, 42.7)),
        (-53.458, d14, None),
        (-187.24, 0.95, (1.963, 24.1)),  # 15
        (61.641, 0.27, None),
        (94.276, 3.65, (1.54072, 47.2)),
        (-39.393, 0.15, None),
        (54.961, 2.1, (1.95375, 32.3)),
        (287.68, d20, None),  # 20
        (-507.302, 2.77, (1.85896, 22.7)),
        (-45.863, 1.2, (1.72916, 54.7)),
        (35.643, d23, None),
        (-41.056, 1.0, (2.001, 29.1)),
        (-55.222, d25, None),  # 25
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
