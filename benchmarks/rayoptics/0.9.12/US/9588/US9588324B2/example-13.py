"""US9588324B2/example-13: zoom lens, 12 elements, 14.4 to 41.47 mm, f/3.63 to 5.78. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d20, d22
    1: (14.4, 3.63, 39.65, 0.5, 4.06, 10.35, 8.99, 0.5),
    2: (24.1, 4.6, None, 2.46, 4.85, 4.95, 8.56, 6.56),
    3: (41.47, 5.78, None, 3.65, 5.7, 1.5, 8.09, 17.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.86787e-05, 6.42771e-07, 1.41627e-10, 0.0),
    7: (0.0, -3.62299e-05, 5.99754e-07, 0.0, 0.0),
    10: (0.0, -8.77871e-06, 1.62821e-07, 0.0, 0.0),
    18: (0.0, -4.75946e-05, 5.716e-07, -1.3768e-08, 8.46515e-10),
}  # fmt: skip


def rows(d3, d9, d11, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.621, 0.7, (1.94595, 17.98)),  # 1
        (28.115, 3.88, (1.72916, 54.68)),
        (-111.239, d3, None),
        (-91.283, 0.7, (1.91082, 35.25)),
        (15.638, 4.06, None),  # 5
        (222.881, 0.7, (1.8061, 40.92)),
        (41.464, 0.5, None),
        (21.455, 3.92, (1.92286, 20.88)),
        (-45.762, d9, None),
        (-18.557, 0.9, (1.7432, 49.34)),  # 10
        (297.27, d11, None),
        (14.303, 2.38, (1.55332, 71.68)),
        (-46.278, 0.5, None),
        (13.467, 2.65, (1.497, 81.61)),
        (-21.031, 0.7, (1.90366, 31.32)),  # 15
        (79.439, 1.0, None),
        (0.0, 3.12, None),  # 17: stop
        (21.799, 4.5, (1.58313, 59.38)),
        (-8.227, 1.2, (1.804, 46.57)),
        (-47.738, d20, None),  # 20
        (-7.628, 0.7, (1.72916, 54.68)),
        (-17.465, d22, None),
        (0.0, 3.5, (1.51633, 64.14)),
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
