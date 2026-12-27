"""US9588324B2/example-14: zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d8, d12, d21, d25
    1: (12.4, 1.8, 45.89, 0.5, 8.0, 9.07, 1.27, 10.0),
    2: (21.04, 2.2, None, 8.97, 4.78, 4.61, 1.11, 16.23),
    3: (35.71, 2.42, None, 16.64, 3.5, 0.85, 0.5, 25.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.48792e-05, -1.30631e-08, -3.69361e-11),
    5: (0.0, -7.2473e-06, 1.0372e-07, 0.0),
    9: (0.0, -4.15466e-06, 1.45187e-08, 0.0),
    14: (0.0, -1.00368e-05, 1.36206e-09, 6.60413e-11),
    15: (0.0, 3.34876e-05, -2.98206e-08, 0.0),
    21: (0.0, 1.58836e-04, -4.7586e-07, 4.52794e-09),
    24: (0.0, -8.26162e-05, -2.59457e-07, 0.0),
    25: (0.0, -1.24181e-04, 2.75686e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d12, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.908, 1.2, (1.92286, 20.88)),  # 1
        (31.848, 6.19, (1.72916, 54.68)),
        (264.433, d3, None),
        (286.522, 0.7, (1.85135, 40.1)),
        (12.657, 5.86, None),  # 5
        (-59.905, 0.7, (1.83481, 42.71)),
        (33.678, 2.46, (1.94595, 17.98)),
        (-82.685, d8, None),
        (-17.0, 0.7, (1.85135, 40.1)),
        (-86.064, 0.5, None),  # 10
        (116.906, 1.56, (1.90366, 31.32)),
        (-73.18, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (18.074, 6.66, (1.7432, 49.34)),
        (-43.085, 2.36, None),  # 15
        (31.719, 5.36, (1.58313, 59.38)),
        (-17.702, 0.7, (1.92286, 20.88)),
        (263.171, 0.58, None),
        (-173.828, 0.7, (1.85135, 40.1)),
        (27.138, 6.81, (1.58313, 59.38)),  # 20
        (-15.157, d21, None),
        (-34.349, 4.6, (1.94595, 17.98)),
        (-20.534, 1.01, None),
        (-22.657, 0.8, (1.85135, 40.1)),
        (327.601, d25, None),  # 25
        (0.0, 4.0, (1.51633, 64.14)),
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
