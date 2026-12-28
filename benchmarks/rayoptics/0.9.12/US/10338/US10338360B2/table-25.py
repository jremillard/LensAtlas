"""US10338360B2/table-25: zoom lens, 15 elements, 71.999 to 291.198 mm, f/4.1 to 6.4. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d18, d23, d26
    1: (71.999, 4.1, 11.2, 3.908, 25.643, 4.503, 20.239, 22.018, 39.002557),
    2: (147.929, 4.96, 5.4, 49.052, 16.628, 19.698, 14.059, 16.569, 44.451794),
    3: (291.198, 6.4, 2.7, 73.418, 8.09, 40.916, 1.379, 3.3, 57.719377),
}


def rows(d5, d10, d16, d18, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.212, 5.94, (1.48749, 70.24)),  # 1
        (579.395, 0.15, None),
        (98.922, 1.7, (1.762, 40.1)),
        (45.041, 8.27, (1.497, 81.55)),
        (253.781, d5, None),  # 5
        (-186.376, 1.2, (1.8044, 39.58)),
        (23.884, 2.96, (1.84666, 23.78)),
        (167.039, 2.101, None),
        (-52.427, 1.1, (1.804, 46.58)),
        (278.728, d10, None),  # 10
        (-120.109, 3.22, (1.65844, 50.88)),
        (-37.628, 0.2, None),
        (46.936, 4.92, (1.497, 81.55)),
        (-58.295, 1.2, (1.90366, 31.31)),
        (-165.766, 2.7, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-37.889, 1.1, (1.8044, 39.58)),
        (-81.68, d18, None),
        (-257.534, 3.54, (1.7725, 49.62)),
        (-41.773, 0.2, None),  # 20
        (55.108, 5.272, (1.48749, 70.24)),
        (-38.704, 1.0, (1.90366, 31.31)),
        (-111.116, d23, None),
        (-467.599, 2.11, (1.84666, 23.78)),
        (-45.763, 1.0, (1.7725, 49.6)),  # 25
        (33.276, d26, None),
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
