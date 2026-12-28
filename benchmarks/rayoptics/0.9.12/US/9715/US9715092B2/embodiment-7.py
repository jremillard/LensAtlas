"""US9715092B2/embodiment-7: zoom lens, 10 elements, 1.1 to 5.51 mm, f/1.6 to 3.5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.1, 1.6, None, 27.47, 1.5, 1.52),
    2: (2.82, 2.3, None, 7.31, 5.97, 3.21),
    3: (5.51, 3.5, 42.6, 1.5, 7.08, 12.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.436427, -1.60904e-04, -1.70189e-06, 1.0308e-08, -2.33625e-09),
    11: (0.0, 6.18458e-05, -2.28778e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.396, 1.1, (1.7725, 49.6)),  # 1
        (11.101, 4.55, None),
        (41.771, 0.75, (1.7725, 49.6)),
        (6.372, 7.37, None),
        (-20.443, 0.45, (1.6968, 55.5)),  # 5
        (10.652, 0.15, None),
        (10.135, 3.17, (1.95906, 17.5)),
        (29.037, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (15.418, 5.98, (1.6935, 53.2)),  # 10
        (-257.173, 1.62, None),
        (34.506, 0.4, (1.84666, 23.8)),
        (10.648, 2.25, (1.497, 81.5)),
        (-16.962, 0.15, None),
        (68.193, 1.24, (1.497, 81.5)),  # 15
        (-14.0, d16, None),
        (-37.064, 0.7, (1.7725, 49.6)),
        (-93.359, d18, None),
        (12.012, 2.17, (1.497, 81.5)),
        (-76.369, 2.0, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.49, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
