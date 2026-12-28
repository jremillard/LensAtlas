"""US11229349B2/table-16: zoom lens, 10 elements, 41.042 to 115.84 mm, f/11.4 to 32.18. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16
    1: (41.042, 11.401, 15.164, 1.96, 32.024, 33.39),
    2: (65.022, 18.062, 9.434, 16.551, 27.029, 23.795),
    3: (115.84, 32.178, 5.274, 27.994, 37.155, 2.226),
}


def rows(d5, d11, d16):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 6.852, None),  # 1: stop
        (-9.018, 0.5, (1.8503, 32.27)),
        (-10.789, 0.2, None),
        (308.653, 2.66, (1.497, 81.61)),
        (-14.998, d5, None),  # 5
        (-14.091, 0.7, (1.8348, 42.72)),
        (44.283, 1.24, None),
        (-19.461, 1.0, (1.8348, 42.72)),
        (-42.747, 0.2, None),
        (120.455, 4.022, (1.6477, 33.84)),  # 10
        (-15.011, d11, None),
        (164.593, 6.656, (1.6385, 55.45)),
        (-43.55, 0.2, None),
        (47.16, 9.112, (1.497, 81.61)),
        (-38.35, 1.5, (1.8467, 23.78)),  # 15
        (-124.286, d16, None),
        (-74.575, 4.318, (1.8467, 23.78)),
        (-18.298, 1.5, (1.8503, 32.27)),
        (63.815, 11.766, None),
        (0.0, 4.2, (1.5168, 64.2)),  # 20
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
