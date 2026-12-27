"""US8049969B2/example-3: zoom lens, 9 elements, 4.52 to 23.6 mm, f/2.9 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16, d18
    1: (4.52, 2.9, 45.85, 24.51, 1.45, 2.1, 1.73),
    2: (11.53, 4.28, None, 6.73, 2.71, 6.97, 4.08),
    3: (23.6, 6.0, None, 1.83, 10.02, 13.76, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.49792e-04, -6e-06, 1.95148e-08, 0.0),
    2: (0.0, 4.83437e-05, 1.20289e-05, 6.18006e-08, -7.30695e-09),
    3: (0.0, -5.0042e-04, 4.82138e-06, -1.97022e-08, 0.0),
    4: (0.0, -4.09429e-04, 2.54425e-06, 0.0, 0.0),
    6: (0.0, -5.03622e-04, -9.27314e-06, -6.04749e-07, 0.0),
    7: (0.0, -1.37694e-04, -9.18372e-06, -5.22518e-07, 0.0),
    17: (0.0, 2.86793e-04, 5.56408e-06, 4.77748e-08, 1.2574e-09),
    18: (0.0, 4.3e-04, 7e-06, 2e-07, 1e-09),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-58.252, 0.69, (1.76802, 49.24)),  # 1
        (7.349, 3.1, None),
        (9.916, 2.0, (2.00179, 19.31)),
        (13.854, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (9.029, 1.8, (1.51633, 64.14)),
        (-93.008, 0.05, None),
        (30.0, 2.17, (1.497, 81.54)),
        (-16.435, 0.05, None),
        (9.171, 2.29, (1.85135, 40.1)),  # 10
        (-73.87, 0.5, (2.0033, 28.27)),
        (5.453, 1.1, None),
        (70.957, 1.3, (1.497, 81.54)),
        (-25.063, d14, None),
        (-14.958, 0.74, (1.497, 81.54)),  # 15
        (-31.945, d16, None),
        (13.56, 2.78, (1.77377, 47.17)),
        (112.969, d18, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
