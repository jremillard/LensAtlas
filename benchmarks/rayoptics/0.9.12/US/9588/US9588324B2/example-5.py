"""US9588324B2/example-5: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d20, d24
    1: (12.4, 1.8, 45.89, 0.5, 7.82, 8.82, 5.06, 0.5),
    2: (21.0, 2.2, None, 9.21, 4.71, 4.7, 3.77, 6.5),
    3: (35.71, 2.42, None, 13.74, 3.5, 0.85, 1.93, 17.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.81467e-05, 3.09834e-07, -9.63665e-10),
    7: (0.0, -4.86669e-05, 3.31061e-07, -1.34659e-09),
    10: (0.0, 1.1573e-05, 2.74006e-08, 0.0),
    13: (0.0, -1.70391e-05, 3.30338e-08, -7.73732e-11),
    14: (0.0, 2.69949e-05, -2.00715e-08, 0.0),
    20: (0.0, 9.98703e-05, 2.72487e-08, 2.46088e-09),
    24: (0.0, -5.1523e-05, 6.99408e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.222, 1.2, (1.92286, 20.88)),  # 1
        (38.174, 5.51, (1.72916, 54.68)),
        (497.836, d3, None),
        (328.273, 0.7, (1.8061, 40.92)),
        (14.018, 5.32, None),  # 5
        (77.529, 0.7, (1.85135, 40.1)),
        (22.181, 0.9, None),
        (29.124, 2.84, (1.94595, 17.98)),
        (-656.103, d9, None),
        (-16.079, 0.7, (1.85135, 40.1)),  # 10
        (-33.5, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (20.113, 7.0, (1.7432, 49.34)),
        (-32.515, 1.75, None),
        (24.856, 6.15, (1.59201, 67.02)),  # 15
        (-17.819, 0.7, (1.92286, 20.88)),
        (-188.178, 2.95, None),
        (-70.65, 0.7, (1.85135, 40.1)),
        (14.828, 6.24, (1.58313, 59.38)),
        (-17.279, d20, None),  # 20
        (-35.139, 2.94, (1.94595, 17.98)),
        (-17.515, 1.99, None),
        (-13.833, 0.8, (1.85135, 40.1)),
        (-67.837, d24, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
