"""US10095011B2/table-17: zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d33
    1: (16.48, 2.9, 42.0, 2.931, 21.82, 7.37, 37.500137),
    2: (28.36, 2.9, 26.8, 16.289, 8.716, 3.172, 51.166483),
    3: (48.5, 2.9, 16.3, 32.202, 1.178, 1.132, 66.989856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.81e-05, -3.74e-08, 1.881e-10, -5.421e-13, 8.606e-16),
    19: (0.0, -2.784e-06, 9.257e-11, -1.393e-11, 7.134e-14, 0.0),
    28: (0.0, 2.817e-05, 5.01e-09, 5.942e-11, -1.443e-13, 0.0),
}  # fmt: skip


def rows(d5, d15, d23, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (371.451, 1.5, (1.84666, 23.8)),  # 1
        (124.307, 5.041, (1.7725, 49.6)),
        (427.574, 0.15, None),
        (58.075, 5.575, (1.7725, 49.6)),
        (143.096, d5, None),  # 5
        (77.634, 0.3, (1.52972, 42.7)),
        (52.381, 1.2, (1.883, 40.8)),
        (15.605, 10.4, None),
        (-39.419, 1.0, (1.883, 40.8)),
        (53.009, 0.514, None),  # 10
        (40.187, 5.038, (1.65412, 39.7)),
        (-30.468, 1.658, None),
        (-19.612, 1.0, (1.72916, 54.7)),
        (124.288, 3.221, (1.84666, 23.8)),
        (-45.338, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (50.915, 1.289, (1.84666, 23.8)),
        (42.429, 4.275, (1.83481, 42.7)),
        (-67.601, 0.2, None),
        (39.622, 3.524, (1.497, 81.6)),  # 20
        (423.705, 3.069, None),
        (-35.056, 1.2, (1.883, 40.8)),
        (106.997, d23, None),
        (33.962, 7.381, (1.497, 81.6)),
        (-41.041, 1.0, None),  # 25
        (-4518.851, 2.5, (1.84666, 23.8)),
        (78.977, 0.5, (1.52972, 42.7)),
        (335.441, 2.247, None),
        (-63.564, 1.0, (1.90366, 31.3)),
        (81.792, 5.9, (1.497, 81.6)),  # 30
        (-35.394, 1.0, None),
        (-255.429, 5.753, (1.744, 44.8)),
        (-40.624, d33, None),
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
