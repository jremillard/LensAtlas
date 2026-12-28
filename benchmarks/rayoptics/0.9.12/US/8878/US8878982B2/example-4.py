"""US8878982B2/example-4: zoom lens, 12 elements, 4.61 to 45.96 mm, f/1.44 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d23, d25
    1: (4.61, 1.44, 27.05, 0.79, 11.78, 12.83, 5.49, 1.69, 4.007144),
    2: (18.97, 2.6, 6.79, 16.27, 3.33, 5.8, 2.86, 4.32, 4.00941),
    3: (45.96, 3.0, 2.8, 21.71, 2.0, 1.7, 5.69, 1.49, 4.010584),
}

ASPHERES = {  # surface: K, A5, A6, A7
    13: (-16.38, -7.113e-06, 0.0, -3.915e-07),
    14: (-4.473, -2.763e-07, 0.0, -1.853e-07),
}  # fmt: skip


def rows(d5, d11, d12, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.549, 1.2, (1.84666, 23.9)),  # 1
        (19.583, 3.5, (1.60311, 60.6)),
        (95.535, 0.25, None),
        (24.751, 2.29, (1.804, 46.6)),
        (88.129, d5, None),  # 5
        (35.581, 0.65, (1.883, 40.8)),
        (6.075, 3.33, None),
        (-22.253, 0.6, (1.60311, 60.6)),
        (17.522, 0.2, None),
        (11.393, 1.97, (1.92286, 18.9)),  # 10
        (30.141, d11, None),
        (0.0, d12, None),  # 12: stop
        (23.569, 2.21, (1.72903, 54)),
        (-23.471, 0.3, None),
        (-288.915, 0.87, (1.84666, 23.9)),  # 15
        (19.769, 0.94, None),
        (16.62, 4.65, (1.6968, 55.5)),
        (-14.441, 1.79, None),
        (-65.099, 1.0, (1.59282, 68.6)),
        (9.559, d20, None),  # 20
        (13.786, 3.32, (1.804, 46.6)),
        (-11.204, 0.87, (1.92286, 18.9)),
        (-39.171, d23, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, d25, None),  # 25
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
