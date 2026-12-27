"""US9488813B2/embodiment-3: zoom lens, 18 elements, 1 to 2.714 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d23, d26, d28, d30, d32
    1: (0.9996, 2.92046, 17.2278, 0.0209, 0.181, 0.1689, 0.1553, 0.1131, 0.3153, 0.0249, 0.157459),
    2: (1.6473, 2.9152, None, 0.5856, 0.0804, 0.0697, 0.1276, 0.1701, 0.0611, 0.1688, 0.42373),
    3: (2.7144, 2.92092, None, 1.1007, 0.0209, 0.03, 0.0218, 0.3323, 0.0209, 0.4983, 0.156945),
}


def rows(d5, d13, d18, d23, d26, d28, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.3967, 0.0335, (1.69895, 30)),  # 1
        (1.3376, 0.119, (1.497, 81.6)),
        (-15.3453, 0.0014, None),
        (1.1902, 0.0729, (1.497, 81.6)),
        (2.5685, d5, None),  # 5
        (0.6816, 0.0195, (1.48749, 70.4)),
        (0.3654, 0.1028, None),
        (-0.9789, 0.0195, (1.51742, 52.1)),
        (0.4091, 0.1046, (2.001, 29.1)),
        (-3.1431, 0.0209, None),  # 10
        (0.0, 0.1132, None),  # 11: stop
        (-0.5621, 0.0167, (1.8, 29.8)),
        (2.116, d13, None),
        (12.3067, 0.0195, (2.00069, 25.5)),
        (0.6309, 0.0859, (1.59282, 68.6)),  # 15
        (-0.7, 0.0014, None),
        (1.0047, 0.0512, (1.8042, 46.5)),
        (-2.1186, d18, None),
        (-1.0534, 0.0263, (2.001, 29.1)),
        (-0.683, 0.0014, None),  # 20
        (4.3019, 0.0529, (1.497, 81.6)),
        (-0.695, 0.0195, (1.80518, 25.5)),
        (-11.1249, d23, None),
        (-8.7459, 0.0625, (1.92286, 20.9)),
        (-0.5518, 0.0167, (1.90366, 31.3)),  # 25
        (0.8086, d26, None),
        (1.0264, 0.0694, (2.001, 29.1)),
        (-3.0445, d28, None),
        (-2.1048, 0.0195, (1.69895, 30)),
        (1.2989, d30, None),  # 30
        (1.5406, 0.0441, (1.95375, 32.3)),
        (10.1017, d32, None),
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
