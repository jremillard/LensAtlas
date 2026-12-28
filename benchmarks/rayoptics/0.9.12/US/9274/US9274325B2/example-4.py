"""US9274325B2/example-4: zoom lens, 17 elements, 56.14 to 245 mm, f/4.5 to 6.45. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d29
    1: (56.14, 4.5, 13.67, 1.1, 16.56, 3.07, 19.0),
    2: (134.3, 5.09, 5.81, 41.69, 5.97, 5.48, 24.71),
    3: (245.0, 6.45, 3.19, 54.52, 0.8, 2.1, 47.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, 1.67355e-06, 5.18302e-09, -5.81024e-12, 0.0, 0.0),
    17: (0.0, -7.70609e-05, 3.71235e-07, 6.24668e-09, 3.25717e-11, -3.839e-13),
    18: (0.0, 9.54832e-07, 5.46359e-07, 7.60292e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.233, 2.87, (1.497, 81.5)),  # 1
        (167.242, 0.2, None),
        (78.044, 1.5, (1.83481, 42.7)),
        (43.207, 6.2, (1.497, 81.5)),
        (-354.013, d5, None),  # 5
        (-239.68, 0.9, (1.804, 46.6)),
        (20.369, 2.7, (1.92286, 18.9)),
        (40.942, 2.35, None),
        (-30.294, 0.9, (1.883, 40.8)),
        (-153.408, d10, None),  # 10
        (25.748, 2.95, (1.73077, 40.5)),
        (-1099.756, 6.8, None),
        (16.687, 5.0, (1.497, 81.5)),
        (-41.672, 0.9, (1.84666, 23.9)),
        (34.913, 2.9, None),  # 15
        (0.0, 3.1, None),  # 16: stop
        (66.324, 1.75, (1.58313, 59.4)),
        (-96.587, 3.5, None),
        (-61.262, 1.8, (1.8061, 33.3)),
        (-18.771, 0.6, (1.6935, 53.2)),  # 20
        (34.899, 5.38, None),
        (25.498, 2.63, (1.48749, 70.2)),
        (-25.661, d23, None),
        (274.578, 0.6, (1.59522, 67.7)),
        (16.885, 1.14, (1.8, 29.8)),  # 25
        (19.063, 16.04, None),
        (-37.712, 2.91, (1.70154, 41.2)),
        (-14.184, 1.0, (1.59522, 67.7)),
        (-64.449, d29, None),
        (0.0, 1.7, (1.544, 60)),  # 30
        (0.0, 1.94, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
