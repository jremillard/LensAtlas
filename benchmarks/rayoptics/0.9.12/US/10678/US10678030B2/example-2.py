"""US10678030B2/example-2: zoom lens, 15 elements, 69.5 to 294 mm, f/4.68 to 6.21. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d26
    1: (69.5, 4.68, 11.68, 10.321, 29.998, 38.701794),
    2: (100.0, 4.68, 8.0, 39.61, 25.487, 38.689935),
    3: (294.0, 6.21, 2.73, 72.692, 2.0, 64.263902),
}


def rows(d5, d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.1938, 5.55, (1.5168, 63.88)),  # 1
        (-530.9538, 0.322, None),
        (117.7624, 1.5, (1.62004, 36.4)),
        (44.0268, 7.567, (1.5168, 63.88)),
        (227.1507, d5, None),  # 5
        (-203.0102, 1.0, (1.6968, 55.52)),
        (21.2424, 3.233, (1.80518, 25.45)),
        (48.8169, 2.543, None),
        (-42.1537, 1.0, (1.6968, 55.52)),
        (-6934.7369, d10, None),  # 10
        (47.3275, 3.788, (1.58913, 61.22)),
        (-85.5332, 0.2, None),
        (32.0277, 4.717, (1.58913, 61.22)),
        (-50.8314, 1.0, (1.801, 34.92)),
        (86.4846, 2.418, None),  # 15
        (0.0, 7.395, None),  # 16: stop
        (45.5887, 1.0, (1.801, 34.92)),
        (16.4065, 5.108, (1.48749, 70.31)),
        (-171.1242, 0.227, None),
        (27.3017, 2.684, (1.62004, 36.4)),  # 20
        (74.0712, 3.565, None),
        (-111.4238, 3.422, (1.62004, 36.4)),
        (-15.506, 1.0, (1.56883, 56)),
        (21.5605, 20.1, None),
        (44.9067, 2.022, (1.54814, 45.79)),  # 25
        (69.6291, d26, None),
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
