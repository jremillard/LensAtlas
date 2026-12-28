"""US9116331B2/example-3: zoom lens, 17 elements, 46.883 to 59.383 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d12, d18, d20, d22
    1: (46.883, 3.401, 21.747, 82.66, 4.867, 18.491, 6.078),
    2: (52.398, 3.401, 19.587, 63.366, 31.816, 11.709, 5.203),
    3: (59.383, 3.4, 17.404, 46.047, 59.206, 3.0, 3.842),
}


def rows(d12, d18, d20, d22):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (190.089, 15.08, (1.5168, 64.2)),  # 1
        (-1431.688, 0.3, None),
        (364.361, 7.0, (1.497, 81.61)),
        (84.916, 17.323, None),
        (7065.621, 4.0, (1.497, 81.61)),  # 5
        (102.495, 30.145, None),
        (-63.773, 4.0, (1.60342, 38)),
        (-2465.28, 4.586, None),
        (-419.103, 21.389, (1.7725, 49.65)),
        (-79.834, 78.89, None),  # 10
        (73.002, 6.215, (1.6727, 32.17)),
        (91.356, d12, None),
        (-267.158, 5.0, (1.56883, 56.04)),
        (58.887, 2.127, None),
        (61.435, 15.291, (1.497, 81.61)),  # 15
        (-177.434, 0.3, None),
        (171.807, 6.242, (1.497, 81.61)),
        (-1449.492, d18, None),
        (-84.999, 2.0, (1.497, 81.61)),
        (254.677, d20, None),  # 20
        (64.19, 4.141, (1.6727, 32.17)),
        (136.102, d22, None),
        (0.0, 55.516, None),  # 23: stop
        (-43.506, 2.0, (1.8061, 40.73)),
        (1572.517, 2.755, None),  # 25
        (-563.456, 9.647, (1.497, 81.61)),
        (-53.028, 0.3, None),
        (227.199, 10.782, (1.497, 81.61)),
        (-85.466, 0.3, None),
        (154.117, 3.0, (1.7433, 49.23)),  # 30
        (96.417, 4.16, None),
        (164.074, 8.668, (1.497, 81.61)),
        (-204.947, 0.583, None),
        (109.777, 8.035, (1.497, 81.61)),
        (-2799.915, 23.129, None),  # 35
        (0.0, 116.5, (1.5168, 64.2)),
        (0.0, 5.0, None),
        (0.0, 3.0, (1.48749, 70.45)),
        (0.0, 0.5, None),
        (0.0, 0.0, None),  # 40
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
