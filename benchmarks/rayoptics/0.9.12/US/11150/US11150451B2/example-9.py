"""US11150451B2/example-9: zoom lens, 16 elements, 51.25 to 243.75 mm, f/4.6 to 6.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d22, d26, d30
    1: (51.25, 4.6, 15.4, 2.0, 38.113, 16.656, 8.227, 14.321588),
    2: (150.0, 5.72, 5.2, 45.577, 17.247, 6.548, 18.336, 34.527556),
    3: (243.75, 6.4, 3.2, 56.263, 1.633, 2.584, 22.3, 50.041592),
}


def rows(d5, d11, d22, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1416.7912, 2.989, (1.58913, 61.2)),  # 1
        (-147.91784, 0.0, None),
        (61.00249, 2.0, (1.6727, 32.2)),
        (38.2226, 4.859, (1.5168, 63.9)),
        (119.1429, d5, None),  # 5
        (102.36977, 2.902, (1.84666, 23.8)),
        (-68.94932, 0.0, None),
        (-390.03851, 1.0, (1.83481, 42.7)),
        (50.57712, 2.261, None),
        (-32.76989, 1.0, (1.83481, 42.7)),  # 10
        (327.50948, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (63.22768, 4.29, (1.618, 63.3)),
        (-25.88397, 1.0, (1.85026, 32.4)),
        (-67.95813, 0.0, None),  # 15
        (23.41092, 2.701, (1.83481, 42.7)),
        (39.30737, 9.905, None),
        (5597.303, 1.0, (1.83481, 42.7)),
        (16.1284, 3.916, (1.49782, 82.6)),
        (-55.01811, 0.0, None),  # 20
        (93.69151, 2.031, (1.85026, 32.4)),
        (-181.95197, d22, None),
        (-55.96543, 2.264, (1.71736, 29.6)),
        (-23.93891, 1.325, None),
        (-26.15067, 1.0, (1.83481, 42.7)),  # 25
        (157.23705, d26, None),
        (-17.83804, 1.0, (1.49782, 82.6)),
        (-36.29943, 0.0, None),
        (-389.26337, 2.56, (1.85, 27)),
        (-56.49544, d30, None),  # 30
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
