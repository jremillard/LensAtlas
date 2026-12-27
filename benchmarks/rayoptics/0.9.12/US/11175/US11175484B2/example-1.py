"""US11175484B2/example-1: zoom lens, 18 elements, 72.1 to 194 mm, f/4.05 to 4.15. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d26, d30, d32
    1: (72.1, 4.05, 16.93, 2.0, 51.627, 3.0, 20.101, 53.309538),
    2: (99.9, 4.11, None, 19.906, 33.721, 5.594, 17.507, 53.310897),
    3: (194.0, 4.15, None, 51.627, 2.0, 7.658, 15.442, 53.312333),
}


def rows(d5, d12, d26, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (127.6244, 5.534, (1.48749, 70.31)),  # 1
        (1322.7608, 0.2, None),
        (99.4549, 1.7, (1.8061, 33.34)),
        (62.2096, 10.428, (1.497, 81.73)),
        (3849.3448, d5, None),  # 5
        (312.0349, 1.0, (1.7725, 49.62)),
        (39.3277, 8.235, None),
        (38.7701, 3.919, (1.84666, 23.8)),
        (103.1681, 1.0, (1.804, 46.6)),
        (48.5499, 4.12, None),  # 10
        (-74.2974, 1.0, (1.60311, 60.69)),
        (649.2745, d12, None),
        (44.7829, 5.265, (1.72342, 38.03)),
        (-98.4496, 1.019, None),
        (50.548, 5.402, (1.497, 81.73)),  # 15
        (-45.6249, 1.0, (1.902, 25.26)),
        (295.6528, 2.002, None),
        (0.0, 8.326, None),  # 18: stop
        (-54.0959, 3.659, (1.80518, 25.45)),
        (-21.1959, 1.0, (1.66755, 41.87)),  # 20
        (58.7139, 4.25, None),
        (-156.1142, 1.0, (1.90366, 31.27)),
        (28.3088, 5.794, (1.618, 63.34)),
        (-40.0487, 0.2, None),
        (36.9605, 4.316, (1.79952, 42.09)),  # 25
        (-382.7973, d26, None),
        (-306.2135, 2.7, (1.71736, 29.57)),
        (-50.1498, 0.809, None),
        (-55.5576, 1.0, (1.6968, 55.52)),
        (30.3235, d30, None),  # 30
        (50.347, 3.397, (1.603, 65.44)),
        (133.9533, d32, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
