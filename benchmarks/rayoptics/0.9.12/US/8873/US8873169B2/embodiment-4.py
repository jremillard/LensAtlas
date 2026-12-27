"""US8873169B2/embodiment-4: zoom lens, 9 elements, 5.12 to 49 mm, f/3.33 to 6.08. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d16, d18
    1: (5.12, 3.33, 37.81, 1.33, 14.21, 1.0, 1.0, 6.57),
    2: (17.75, 4.69, None, 12.11, 3.07, 4.15, 1.52, 9.97),
    3: (49.0, 6.08, None, 22.48, 0.45, 6.03, 11.19, 4.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1615.61, -7.25163e-06, 1.37358e-07, -1.19462e-09, 5.11325e-12),
    4: (-15.6497, -1.85047e-04, 1.26819e-05, -4.33901e-07, 6.21283e-09),
    5: (-0.862527, -9.93858e-05, 2.71283e-05, -1.68074e-06, 4.40656e-08),
    8: (-1.29443, 1.30136e-04, 2.48392e-05, 2.20976e-06, -3.98877e-07),
    9: (-297.32, -2.7774e-04, 7.79317e-05, -3.65264e-06, -9.96629e-08),
    17: (-0.343047, -1.69549e-05, 3.54151e-06, -1.49724e-07, 2.8678e-09),
}  # fmt: skip


def rows(d3, d7, d14, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.306, 0.8, (2.10205, 16.8)),  # 1
        (18.439, 3.1, (1.55332, 71.7)),
        (-238.729, d3, None),
        (-18.558, 0.7, (1.85135, 40.1)),
        (5.112, 2.5, None),  # 5
        (11.913, 1.0, (2.10205, 16.8)),
        (25.397, d7, None),
        (6.722, 1.2, (1.58313, 59.4)),
        (-41.301, 0.92, None),
        (0.0, 1.48, None),  # 10: stop
        (11.609, 0.5, (1.92286, 18.9)),
        (6.246, 0.46, None),
        (87.268, 1.2, (1.60311, 60.6)),
        (-9.505, d14, None),
        (-44.923, 0.5, (1.883, 40.8)),  # 15
        (41.16, d16, None),
        (11.788, 1.9, (1.55332, 71.7)),
        (-400.833, d18, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.9, None),  # 20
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
