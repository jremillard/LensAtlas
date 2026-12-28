"""US7889439B2/table-7: zoom lens, 14 elements, 29.536 to 107.089 mm, f/4.11 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d25, d31
    1: (29.5364, 4.11, 16.205, 2.0, 9.191, 16.9515, 0.501133),
    2: (65.4997, 4.87, 7.115, 19.6062, 4.7496, 23.3655, 0.50209),
    3: (107.0894, 5.77, 4.395, 25.1011, 1.5, 31.0414, 0.503539),
}


def rows(d5, d12, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (234.2875, 0.95, (1.834, 37.16)),  # 1
        (47.9733, 3.0, (1.49782, 82.52)),
        (-67.6099, 3.99, None),
        (39.4608, 2.4, (1.49782, 82.52)),
        (-1268.7397, d5, None),  # 5
        (-118.4337, 0.8, (1.755, 52.32)),
        (35.2574, 0.9, None),
        (-38.6035, 0.8, (1.72, 50.23)),
        (14.0729, 2.15, (1.84666, 23.78)),
        (-1793.3532, 1.0, None),  # 10
        (-19.9098, 0.8, (1.755, 52.32)),
        (287.2798, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (130.0681, 2.2, (1.49782, 82.52)),
        (-21.0703, 0.1, None),  # 15
        (25.0108, 3.5, (1.603, 65.44)),
        (-13.7558, 0.8, (1.80384, 33.89)),
        (144.9113, 0.1, None),
        (13.1441, 2.7, (1.618, 63.33)),
        (-300.7928, 7.2, None),  # 20
        (-38.5116, 0.8, (1.8061, 40.92)),
        (7.0874, 3.5, (1.62004, 36.26)),
        (-15.7257, 2.0, None),
        (-8.398, 1.2, (1.755, 52.32)),
        (-14.8336, d25, None),  # 25
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 30
        (0.0, d31, None),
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
