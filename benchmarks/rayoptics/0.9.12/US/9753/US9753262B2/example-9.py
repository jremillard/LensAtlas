"""US9753262B2/example-9: zoom lens, 10 elements, 12.88 to 48.46 mm, f/2.8 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19, d21
    1: (12.88, 2.8, 35.45, 29.95, 2.14, 2.57, 2.68, 1.8),
    2: (22.96, 3.5, 24.5, 11.47, 2.6, 5.6, 3.27, 6.96),
    3: (48.46, 5.0, 13.07, 0.39, 5.12, 10.68, 15.52, 8.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.69508e-05, -8.67214e-08, 1.54993e-10),
    2: (0.0, -1.86267e-05, 9.27956e-09, -8.21305e-10),
    3: (0.0, 4.63009e-06, 7.80328e-08, -4.81936e-11),
    6: (-0.957758, 7.20168e-06, -3.3335e-08, 0.0),
    7: (0.0, 8.57196e-06, -4.53608e-08, 0.0),
    13: (0.0, 0.0, 4.26293e-08, 3.59218e-10),
    18: (0.0, -2.85668e-06, 1.21173e-06, -1.00968e-08),
    19: (0.0, 9.91742e-06, 8.92744e-07, -8.10319e-09),
}  # fmt: skip


def rows(d4, d13, d15, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-48.464, 1.0, (1.85135, 40.1)),  # 1
        (15.692, 3.0, None),
        (50.083, 2.14, (2.00178, 19.3)),
        (-350.0, d4, None),
        (0.0, -0.1, None),  # 5
        (19.235, 3.03, (1.76002, 35.7)),
        (-120.502, 0.5, None),
        (16.639, 3.12, (1.58868, 61.2)),
        (-436.095, 0.5, (1.87366, 23.6)),
        (14.869, 2.35, None),  # 10
        (0.0, 7.58, None),  # 11: stop
        (26.441, 3.7, (1.60731, 60.1)),
        (-29.864, d13, None),
        (-19.155, 1.0, (1.6943, 30.2)),
        (-30.867, d15, None),  # 15
        (37.08, 1.78, (1.58698, 61.3)),
        (373.33, 1.9, None),
        (-17.777, 0.7, (1.85135, 40.1)),
        (131.738, d19, None),
        (56.907, 4.0, (1.87803, 35.3)),  # 20
        (-65.228, d21, None),
        (0.0, 1.55, (1.51633, 64.1)),
        (0.0, 2.32, None),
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
