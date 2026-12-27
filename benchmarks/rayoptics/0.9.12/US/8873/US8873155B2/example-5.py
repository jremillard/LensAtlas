"""US8873155B2/example-5: zoom lens, 12 elements, 4.21 to 61.62 mm, f/1.7 to 2.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d23
    1: (4.21, 1.7, 29.08, 0.65, 19.88, 6.96, 6.07),
    2: (16.22, 2.6, None, 13.24, 7.29, 2.67, 10.36),
    3: (61.62, 2.8, None, 19.73, 0.8, 8.76, 4.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.169407, -1.34721e-05, -3.98984e-06, -6.77875e-09),
    15: (0.0487468, -3.00764e-04, 5.41178e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.028, 1.0, (1.84666, 23.9)),  # 1
        (21.29, 4.0, (1.60311, 60.6)),
        (-37187.686, 0.2, None),
        (19.811, 2.6, (1.6968, 55.5)),
        (51.812, d5, None),  # 5
        (32.23, 0.6, (1.883, 40.8)),
        (4.759, 2.35, None),
        (-24.051, 0.5, (1.7725, 49.6)),
        (18.543, 0.34, None),
        (9.377, 1.2, (1.95906, 17.5)),  # 10
        (21.129, d11, None),
        (0.0, 0.7, None),  # 12: stop
        (18.373, 1.6, (1.7433, 49.3)),
        (-342.165, 0.52, None),
        (11.071, 2.0, (1.4971, 81.6)),  # 15
        (-26.997, 0.12, None),
        (18.211, 0.5, (1.84666, 23.9)),
        (8.561, 2.01, None),
        (-10.177, 1.2, (1.48749, 70.2)),
        (-8.592, d20, None),  # 20
        (19.233, 1.8, (1.804, 46.6)),
        (-19.436, 0.55, (1.95906, 17.5)),
        (-49.56, d23, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 25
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
