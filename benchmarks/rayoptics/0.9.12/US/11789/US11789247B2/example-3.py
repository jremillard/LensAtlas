"""US11789247B2/example-3: zoom lens, 9 elements, 6 to 12.57 mm, f/2.06 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (6.0, 2.06, 46.45, 13.68, 2.46, 3.29, 3.8),
    2: (9.07, 3.5, 39.27, 6.38, 4.27, 6.26, 3.45),
    3: (12.57, 4.12, 32.11, 2.23, 6.22, 9.05, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.22721e-04, 1.20429e-06, -8.66153e-09, 2.42431e-11, 0.0),
    2: (-1.24102, 1.85134e-04, -6.1969e-07, 5.26362e-08, -6.70983e-10, 2.05427e-12),
    8: (0.0, 7.91374e-07, 2.32034e-06, -4.76346e-08, 2.49179e-09, 0.0),
    9: (0.0, 2.35429e-04, 3.52727e-06, -1.07827e-07, 6.3926e-09, 0.0),
    16: (0.0, 1.5724e-04, -1.16117e-06, -3.93052e-11, 1.65927e-09, -5.36031e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.258, 0.95, (1.88202, 37.2)),  # 1
        (6.566, 5.77, None),
        (-19.525, 0.6, (1.497, 81.5)),
        (20.269, 1.03, None),
        (24.493, 2.06, (2.00069, 25.5)),  # 5
        (-547.446, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (10.247, 4.34, (1.76802, 49.2)),
        (-41.304, 2.51, None),
        (-32.219, 0.4, (1.90366, 31.3)),  # 10
        (7.557, 4.11, (1.497, 81.5)),
        (-21.857, 0.12, None),
        (33.13, 2.18, (1.59282, 68.6)),
        (-13.578, d14, None),
        (-255.67, 0.5, (1.85135, 40.1)),  # 15
        (18.584, d16, None),
        (36.75, 2.93, (1.72916, 54.7)),
        (-31.544, d18, None),
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),  # 20
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 1.2, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
