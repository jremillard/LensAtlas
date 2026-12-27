"""US7764444B2/example-8: zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.02 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 3.02, 38.215, 20.42, 3.62, 3.2),
    2: (11.0, 4.05, None, 8.95, 3.61, 7.18),
    3: (22.2, 6.0, None, 1.69, 15.88, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.975, 3.12809e-05, 7.45185e-07, -9.67384e-08, 1.05534e-09),
    6: (-0.332, 3.75509e-04, 2.6162e-05, 1.57443e-06, -4.77563e-08),
    9: (0.0, 2.43963e-03, 2.03393e-04, -8.51602e-06, 4.2964e-06),
    11: (0.0, 6.21311e-05, -1.47297e-05, 6.185e-07, 0.0),
    12: (0.0, 4.22943e-04, -9.20454e-05, 7.23541e-06, -2.27064e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.324, 0.5, (1.834, 37.16)),  # 1
        (5.628, 1.42, None),
        (11.062, 2.0, (2.00069, 25.46)),
        (100.197, d4, None),
        (0.0, -0.51, None),  # 5: stop
        (4.058, 4.19, (1.53113, 55.3)),
        (-7.954, 0.1, None),
        (-9.435, 0.7, (2.00069, 25.46)),
        (48.207, 0.46, None),
        (0.0, d10, None),  # 10
        (34.528, 2.44, (1.53113, 55.3)),
        (19.639, d12, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.45, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
