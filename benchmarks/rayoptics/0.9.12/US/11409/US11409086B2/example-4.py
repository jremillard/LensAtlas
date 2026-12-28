"""US11409086B2/example-4: zoom lens, 16 elements, 51.51 to 242.99 mm, f/4.56 to 6.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d25, d29
    1: (51.51, 4.56, 15.9, 13.441, 35.676, 2.936, 36.287, 12.355),
    2: (85.02, 5.08, 9.5, 37.627, 23.863, 6.237, 27.687, 21.015),
    3: (242.99, 6.3, 3.3, 74.711, 2.974, 2.0, 25.101, 38.805),
}


def rows(d5, d10, d22, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.0236, 4.018, (1.5168, 64.1)),  # 1
        (23725.555, 0.2, None),
        (124.2066, 2.3, (1.62004, 36.4)),
        (46.7459, 6.448, (1.48749, 70.3)),
        (2520.5741, d5, None),  # 5
        (-108.3633, 1.5, (1.71999, 50.3)),
        (67.4506, 1.732, None),
        (-93.8776, 1.5, (1.7859, 44.2)),
        (25.8496, 2.766, (1.92286, 20.9)),
        (95.3882, d10, None),  # 10
        (356.2133, 2.426, (1.8061, 41)),
        (-49.9796, 0.1, None),
        (43.5059, 4.168, (1.497, 81.6)),
        (-29.1728, 1.3, (2.001, 29.1)),
        (-549.6229, 2.0, None),  # 15
        (0.0, 14.664, None),  # 16: stop
        (102.2524, 1.3, (1.80518, 25.4)),
        (61.5729, 1.785, None),
        (-112.5322, 2.112, (1.741, 52.8)),
        (-33.221, 0.1, None),  # 20
        (44.6452, 2.092, (1.48749, 70.3)),
        (3129.207, d22, None),
        (36.8126, 2.689, (1.79504, 28.7)),
        (-56.4038, 1.4, (1.8044, 39.6)),
        (22.4986, d25, None),  # 25
        (-105.2591, 3.471, (1.53172, 48.8)),
        (-25.7255, 0.1, None),
        (-29.263, 1.117, (1.834, 37.2)),
        (-519.0719, d29, None),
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
