"""US9235037B2/example-4: zoom lens, 9 elements, 12.24 to 58.8 mm, f/3.57 to 6.41. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d13, d17
    1: (12.24, 3.57, 45.5, 31.436, 1.351, 7.902),
    2: (26.827, 4.67, 22.15, 10.836, 6.338, 14.771),
    3: (58.8, 6.411, 10.65, 0.432, 16.232, 24.024),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.6269e-04, 6.5776e-06, -7.412e-08, 4.5851e-10, -1.2126e-12),
    4: (0.0, -4.1038e-04, 7.116e-06, -8.4794e-08, 5.4616e-10, -1.5066e-12),
    7: (0.0, -1.9874e-05, -1.1876e-07, 1.0444e-08, -7.8229e-11, 0.0),
    8: (0.0, 5.3496e-05, 4.5115e-08, 7.8811e-09, -8.2069e-11, 0.0),
    12: (0.0, -1.4845e-05, -2.2847e-07, 0.0, 0.0, 0.0),
    16: (0.0, 4.8248e-04, -2.1341e-05, 7.3065e-07, -1.0038e-08, 0.0),
    17: (0.0, 5.4853e-04, -2.0589e-05, 6.4057e-07, -7.7778e-09, 0.0),
    18: (0.0, -1.7591e-06, 2.6088e-07, 4.5581e-10, -6.3037e-12, 0.0),
    19: (0.0, 7.3591e-07, 1.1835e-07, 1.8792e-09, -1.0374e-11, 0.0),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.574, 0.8, (1.883, 40.8)),  # 1
        (11.62, 6.331, None),
        (336.342, 1.0, (1.6779, 54.89)),
        (20.395, 0.7, None),
        (29.66, 2.425, (1.92286, 20.88)),  # 5
        (117.997, d6, None),
        (13.389, 3.142, (1.80139, 45.45)),
        (-150.876, 1.1, None),
        (0.0, 1.0, None),  # 9: stop
        (41.539, 0.8, (1.85026, 32.27)),  # 10
        (7.932, 4.724, (1.497, 81.54)),
        (-21.295, 0.0, None),
        (0.0, d13, None),
        (179.666, 1.024, (1.61293, 37)),
        (-111.032, 0.929, None),  # 15
        (-42.967, 1.0, (1.72903, 54.04)),
        (16.268, d17, None),
        (-647.715, 3.744, (1.72903, 54.04)),
        (-27.101, 14.201, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
