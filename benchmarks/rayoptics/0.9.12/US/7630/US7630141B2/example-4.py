"""US7630141B2/example-4: zoom lens, 16 elements, 7.44 to 90.17 mm, f/2.5 to 3.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d28, d30
    1: (7.44, 2.5, 36.5, 1.0, 40.33, 1.29, 14.22, 3.7, 5.579889),
    2: (25.87, 3.1, 12.0, 39.98, 9.34, 14.03, 10.17, 6.96, 5.578856),
    3: (90.17, 3.6, 3.5, 85.65, 1.8, 22.87, 11.35, 2.68, 5.588413),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.148433, 1.54153e-05, 3.68917e-07, -7.67521e-09),
    28: (-78.4496, 5.99482e-05, 5.10736e-07, -1.13419e-09),
}  # fmt: skip


def rows(d5, d12, d18, d21, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (129.3681, 3.0, (1.84666, 23.9)),  # 1
        (76.878, 7.5, (1.583126, 59.4)),
        (3331.9206, 0.2, None),
        (74.1874, 4.5, (1.696797, 55.5)),
        (138.349, d5, None),  # 5
        (52.4076, 1.5, (1.834807, 42.7)),
        (13.9045, 7.8, None),
        (-96.1039, 1.1, (1.772499, 49.6)),
        (43.8328, 0.7, None),
        (23.0329, 4.4, (1.84666, 23.9)),  # 10
        (-166.9463, 1.1, (1.834807, 42.7)),
        (40.9356, d12, None),
        (0.0, 2.85, None),  # 13: stop
        (55.4646, 2.6, (1.696797, 55.5)),
        (-37.4229, 0.5, None),  # 15
        (143.4269, 3.4, (1.603112, 60.6)),
        (-18.5766, 0.8, (1.84666, 23.9)),
        (-52.0513, d18, None),
        (-16.4692, 2.5, (1.688931, 31.1)),
        (-12.379, 1.0, (1.51633, 64.1)),  # 20
        (202.3067, d21, None),
        (19.1851, 5.0, (1.696797, 55.5)),
        (-43.2878, 0.2, None),
        (15.6598, 5.0, (1.496999, 81.5)),
        (-19.3663, 0.8, (1.8061, 33.3)),  # 25
        (18.48, 1.3, None),
        (-180.4304, 2.4, (1.583126, 59.4)),
        (-51.6191, d28, None),
        (0.0, 3.5, (1.51633, 64.2)),
        (0.0, d30, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
