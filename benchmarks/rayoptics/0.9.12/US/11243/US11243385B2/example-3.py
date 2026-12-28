"""US11243385B2/example-3: zoom lens, 20 elements, 103 to 420 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d25, d28, d35
    1: (103.0, 4.6, 11.86, 13.7, 26.57, 13.53, 23.32, 20.76, 19.73, 18.6),
    2: (200.0, 5.2, 6.17, 68.29, 19.68, 18.59, 18.27, 12.22, 21.94, 32.31),
    3: (420.0, 7.2, 2.95, 98.51, 2.49, 24.22, 12.63, 1.5, 27.34, 59.53),
}


def rows(d5, d10, d16, d18, d25, d28, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.436, 6.5, (1.497, 81.54)),  # 1
        (2367.137, 0.2, None),
        (152.737, 2.7, (1.6134, 44.27)),
        (71.935, 9.4, (1.43875, 94.66)),
        (1232.271, d5, None),  # 5
        (809.007, 1.5, (1.6968, 55.53)),
        (62.205, 3.7, None),
        (-58.277, 1.5, (1.497, 81.54)),
        (78.375, 2.8, (1.76182, 26.52)),
        (685.735, d10, None),  # 10
        (49.577, 6.0, (1.497, 81.54)),
        (-72.478, 0.2, None),
        (62.006, 6.0, (1.5927, 35.31)),
        (-55.369, 1.5, (1.95375, 32.32)),
        (113.703, 5.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-35.535, 1.1, (1.43875, 94.93)),
        (-149.322, d18, None),
        (-504.865, 3.5, (1.69895, 30.13)),
        (-39.275, 0.2, None),  # 20
        (144.914, 5.2, (1.51742, 52.43)),
        (-32.976, 1.1, (2.0509, 26.94)),
        (-281.312, 0.2, None),
        (51.291, 3.5, (1.497, 81.54)),
        (-180.611, d25, None),  # 25
        (63.009, 3.2, (1.64769, 33.79)),
        (-154.556, 1.2, (1.7725, 49.6)),
        (36.508, d28, None),
        (123.984, 4.0, (1.48749, 70.23)),
        (-67.413, 2.07, None),  # 30
        (-93.888, 1.4, (1.59282, 68.63)),
        (81.759, 3.81, None),
        (-48.665, 1.4, (1.497, 81.54)),
        (45.429, 4.2, (1.72047, 34.71)),
        (309.933, d35, None),  # 35
        (0.0, 1.0, (1.51633, 64.14)),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
