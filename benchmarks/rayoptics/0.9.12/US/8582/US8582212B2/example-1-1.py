"""US8582212B2/example-1-1: zoom lens, 13 elements, 40.804 to 147.015 mm, f/4.08 to 5.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d21, d25
    1: (40.804, 4.08, 15.205, 0.8, 19.251, 10.473, 19.38),
    2: (77.526, 4.45, None, 36.336, 5.3, 10.957, 23.228),
    3: (147.015, 5.87, None, 60.036, 1.022, 2.294, 46.555),
}


def rows(d3, d9, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.805, 5.0, (1.51633, 64.14)),  # 1
        (-87.805, 2.1, (1.78472, 25.68)),
        (-178.563, d3, None),
        (107.059, 1.13, (1.72916, 54.68)),
        (18.723, 1.247, None),  # 5
        (19.754, 2.205, (1.84666, 23.78)),
        (40.83, 1.481, None),
        (-47.239, 1.02, (1.788, 47.37)),
        (340.768, d9, None),
        (0.0, 0.9, None),  # 10: stop
        (36.669, 2.276, (1.497, 81.54)),
        (-101.134, 0.15, None),
        (26.352, 3.17, (1.48749, 70.23)),
        (-39.131, 1.2, (1.91082, 35.25)),
        (401.57, 10.124, None),  # 15
        (-40.884, 0.95, (1.834, 37.16)),
        (33.793, 1.277, None),
        (63.406, 2.973, (1.60311, 60.64)),
        (-25.058, 0.15, None),
        (35.694, 2.29, (1.7725, 49.6)),  # 20
        (-128.815, d21, None),
        (-37.415, 1.7, (1.5927, 35.31)),
        (-22.381, 4.7, None),
        (-19.39, 1.0, (1.60311, 60.64)),
        (86.781, d25, None),  # 25
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
