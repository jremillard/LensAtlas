"""US8018660B2/example-3: zoom lens, 11 elements, 4.37 to 47.83 mm, f/1.99 to 3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.37, 1.99, 27.26, 0.7, 18.5, 5.37, 5.95),
    2: (20.0, 2.76, 6.42, 13.53, 5.66, 2.3, 9.03),
    3: (47.83, 3.0, 2.69, 17.59, 1.61, 6.8, 4.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.522124, -3.33506e-04, -4.12115e-06, -1.7687e-07),
    17: (-2.05164, 3.38348e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.786, 1.1, (1.84666, 23.8)),  # 1
        (20.232, 3.96, (1.60311, 60.6)),
        (-2159.128, 0.18, None),
        (18.26, 2.54, (1.6968, 55.5)),
        (49.651, d5, None),  # 5
        (42.18, 0.65, (1.883, 40.8)),
        (5.328, 2.31, None),
        (-19.325, 0.6, (1.713, 53.9)),
        (12.919, 0.9, None),
        (11.641, 1.34, (1.92286, 18.9)),  # 10
        (55.351, d11, None),
        (0.0, 0.8, None),  # 12: stop
        (7.729, 2.91, (1.58313, 59.4)),
        (-96.38, 1.14, None),
        (15.548, 0.6, (1.80518, 25.4)),  # 15
        (6.869, 0.76, None),
        (11.643, 2.08, (1.58313, 59.4)),
        (101.482, d18, None),
        (16.479, 1.7, (1.7725, 49.6)),
        (-15.999, 0.4, (2.14352, 17.8)),  # 20
        (-34.189, d21, None),
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
