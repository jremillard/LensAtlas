"""US8810916B2/example-5: zoom lens, 10 elements, 8.75 to 42.88 mm, f/4.76 to 7.49. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (8.75, 4.76, 35.035, 0.32, 8.86, 11.35, 0.63, 4.61),
    2: (18.98, 5.21, None, 5.84, 3.34, 6.52, 6.27, 3.82),
    3: (42.88, 7.49, None, 8.65, 0.53, 0.32, 14.17, 2.11),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 8.10896e-06, 0.0),
    10: (-1.129, -1.19491e-04, 0.0),
    12: (0.0, -1.19231e-04, 1.91009e-06),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.159, 0.69, (1.92286, 20.88)),  # 1
        (13.693, 1.93, (1.7432, 49.34)),
        (-169.79, d3, None),
        (271.47, 0.63, (1.883, 40.76)),
        (7.53, 1.81, None),  # 5
        (-11.35, 0.63, (1.804, 46.57)),
        (5.768, 1.66, (1.84666, 23.78)),
        (84.709, d8, None),
        (0.0, 0.63, None),  # 9: stop
        (17.4, 1.17, (1.58913, 61.14)),  # 10
        (-17.212, d11, None),
        (17.989, 2.62, (1.497, 81.54)),
        (-6.333, 0.95, (1.84666, 23.78)),
        (-9.448, d14, None),
        (-55.557, 0.84, (1.883, 40.76)),  # 15
        (10.536, d16, None),
        (26.514, 2.25, (1.744, 44.78)),
        (-18.309, 15.88, None),
        (0.0, 1.13, (1.51633, 64.14)),
        (0.0, 1.18, None),  # 20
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
