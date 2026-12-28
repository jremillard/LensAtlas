"""US9274325B2/example-5: zoom lens, 17 elements, 56.6 to 195 mm, f/4.44 to 6.45. RayOptics 0.9.12.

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
    1: (56.6, 4.44, 13.57, 1.36, 16.08, 2.0, 15.0),
    2: (136.0, 5.73, 5.74, 25.98, 5.54, 2.29, 29.95),
    3: (195.0, 6.45, 4.01, 32.73, 0.8, 2.1, 38.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -6.58448e-05, 4.20856e-07, 8.60004e-09, 3.74105e-12, -5.30209e-13),
    18: (0.0, 7.52431e-06, 6.99599e-07, 1.00569e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.999, 3.0, (1.51633, 64.1)),  # 1
        (199.205, 0.2, None),
        (79.213, 1.5, (1.804, 46.6)),
        (32.093, 5.2, (1.497, 81.5)),
        (-264.415, d5, None),  # 5
        (-114.148, 0.9, (1.713, 53.9)),
        (17.305, 2.7, (1.84666, 23.8)),
        (45.783, 2.21, None),
        (-37.834, 0.9, (1.834, 37.2)),
        (207.695, d10, None),  # 10
        (22.376, 3.6, (1.8061, 33.3)),
        (-1211.448, 1.9, None),
        (15.765, 5.0, (1.497, 81.5)),
        (-118.529, 0.9, (1.92286, 18.9)),
        (24.712, 2.9, None),  # 15
        (0.0, 3.1, None),  # 16: stop
        (81.614, 2.2, (1.854, 40.4)),
        (5000.0, 3.5, None),
        (-1110.863, 0.6, (1.91082, 35.3)),
        (15.81, 1.7, (1.92286, 18.9)),  # 20
        (28.812, 3.0, None),
        (18.361, 2.8, (1.497, 81.5)),
        (-32.586, d23, None),
        (27.025, 2.0, (1.80809, 22.8)),
        (-44.006, 0.6, (2.0033, 28.3)),  # 25
        (17.052, 11.54, None),
        (-22.892, 3.3, (2.001, 29.1)),
        (-13.107, 1.0, (1.60311, 60.6)),
        (-63.93, d29, None),
        (0.0, 1.7, (1.544, 60)),  # 30
        (0.0, 1.6, None),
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
