"""US8675278B2/embodiment-1: zoom lens, 12 elements, 4.5 to 81 mm, f/3.6 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d24, d28
    1: (4.5, 3.6, 44.2, 0.4, 15.965, 5.652, 3.827, 0.591674),
    2: (19.0, 5.0, 11.5, 15.22, 5.066, 8.434, 10.2, 0.594229),
    3: (81.0, 6.0, 2.9, 27.605, 1.051, 18.949, 2.001, 0.601552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.256e-04, -1.086e-05, 6.229e-07, -1.204e-08),
    12: (0.0, -2.53e-05, -1.826e-06, 3.07e-07, 0.0),
    14: (-1.0, -9.41e-05, 1.106e-05, -1.277e-06, -1.31e-07),
    15: (0.0, 1.956e-05, 1.987e-05, -3.049e-06, 0.0),
    21: (0.0, -1.644e-04, 2.742e-05, -2.153e-06, 5.474e-08),
    22: (0.0, 1.804e-03, -1.278e-04, 8.715e-07, 5.781e-08),
    23: (0.0, 1.804e-03, -1.386e-04, 2.779e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d20, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.718, 0.85, (2.001, 29.1)),  # 1
        (25.114, 0.229, None),
        (25.925, 3.3, (1.435, 95)),
        (-6882.285, 0.1, None),
        (25.493, 2.65, (1.59282, 68.6)),  # 5
        (199.262, d6, None),
        (97.32, 0.7, (1.83481, 42.7)),
        (5.594, 2.6, None),
        (-17.397, 0.7, (1.755, 52.3)),
        (8.036, 0.1, None),  # 10
        (7.275, 1.92, (1.82115, 24.1)),
        (-1000.0, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (7.742, 1.28, (1.59201, 67)),
        (-49.584, 0.1, None),  # 15
        (6.842, 1.6, (1.497, 81.6)),
        (-16.81, 0.65, (1.90366, 31.3)),
        (-40.539, 0.1, None),
        (8.943, 0.6, (1.91082, 35.2)),
        (4.195, d20, None),  # 20
        (12.526, 2.46, (1.54358, 55.7)),
        (-13.493, 0.1, None),
        (-12.518, 0.7, (1.60641, 27.2)),
        (-81.176, d24, None),
        (0.0, 0.3, (1.5168, 64.2)),  # 25
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d28, None),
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
