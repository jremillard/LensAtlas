"""US8325424B2/table-39: zoom lens, 8 elements, 5.145 to 24.258 mm, f/3.4 to 6.21. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1453, 3.39777, 39.6513, 0.5, 14.541, 1.8762, 5.7217, 0.506958),
    2: (11.1795, 4.28927, None, 6.6971, 5.6054, 5.9504, 5.8647, 0.482431),
    3: (24.2583, 6.21311, None, 12.277, 1.45, 15.455, 2.4832, 0.495241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.36523e-05, 9.09025e-08, -2.14561e-09, 1.60945e-11),
    4: (0.0, 2.88191e-04, -4.57427e-06, 4.34209e-08, -2.20674e-10),
    5: (-3.39371, 2.17647e-03, -4.18815e-05, 9.46075e-07, -1.34979e-08),
    9: (-0.288099, -2.3838e-04, -5.03439e-06, 6.9251e-07, 2.49143e-07),
    14: (0.0, -3.29945e-05, 1.29659e-05, -6.41813e-07, 1.26725e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.05992, 0.7, (2.14422, 17.5)),  # 1
        (46.46025, 2.5, (1.883, 40.8)),
        (-47.7771, d3, None),
        (-22.51907, 0.9, (1.85976, 40.6)),
        (5.49697, 0.9678, None),  # 5
        (7.89898, 1.7, (2.0017, 20.6)),
        (21.79417, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.55112, 2.5, (1.85976, 40.6)),
        (21.65382, 0.4, (2.0017, 20.6)),  # 10
        (4.17957, 0.6, None),
        (22.76037, 1.5, (1.883, 40.8)),
        (-13.1901, d13, None),
        (-136.7389, 1.8, (1.8042, 46.5)),
        (-15.86951, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
