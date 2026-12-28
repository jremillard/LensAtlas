"""US8213092B2/embodiment-2: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.28 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.28, 35.48, 29.74, 2.29, 3.05, 2.01),
    2: (17.81, 4.07, 12.27, 3.84, 6.66, 9.33, 6.27),
    3: (34.8, 7.0, 6.35, 1.1, 10.68, 22.6, 3.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (54.307, 2.85728e-05, -7.75299e-07, 1.27376e-08, -5.7523e-11),
    2: (-1.4024, 3.28733e-04, -2.18746e-06, 3.99269e-08, -5.53763e-11),
    6: (0.0647004, -6.81213e-05, -6.5924e-08, -4.99637e-08, -1.12981e-09),
    7: (-1616.48, -2.27104e-05, -1.12663e-06, -4.72041e-09, -3.26813e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-118.886, 1.0, (1.80604, 40.8)),  # 1
        (7.076, 2.8, None),
        (12.685, 1.8, (1.92286, 18.9)),
        (24.113, d4, None),
        (0.0, -0.6, None),  # 5: stop
        (9.879, 2.5, (1.84862, 40)),
        (198.174, 0.38, None),
        (8.427, 2.4, (1.71999, 50.2)),
        (-12.929, 0.9, (2.0033, 28.3)),
        (6.021, 1.3, None),  # 10
        (19.416, 1.4, (1.7725, 49.6)),
        (-17.011, 0.0, None),
        (0.0, d13, None),
        (-21.922, 0.65, (1.883, 40.8)),
        (124.435, 0.2, None),  # 15
        (0.0, d16, None),
        (15.316, 2.0, (1.7725, 49.6)),
        (-135.554, d18, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.64, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
