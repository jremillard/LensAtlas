"""US11036044B2/embodiment-4: lens with several focus positions, 15 elements, 34.19 to 34.28 mm,
f/1.45. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d22, d25, d27
    1: (34.19, 1.45, 32.33, 6.11, 4.84, 12.95),
    2: (34.1, 1.45, 32.39, 3.62, 7.33, 12.94),
    3: (34.28, 1.45, 32.26, 8.95, 2.0, 12.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (4.82454, 1.27386e-05, 2.4658e-09, -1.63965e-11, 1.16481e-14),
}  # fmt: skip


def rows(d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (320.116, 2.8, (1.51633, 64.1)),  # 1
        (41.977, 5.78, None),
        (174.176, 2.3, (1.51823, 58.9)),
        (39.095, 14.53, None),
        (83.274, 4.44, (1.7725, 49.6)),  # 5
        (-395.333, 6.26, None),
        (57.067, 5.14, (1.7725, 49.6)),
        (-200.681, 8.71, None),
        (607.365, 6.47, (1.7725, 49.6)),
        (-28.883, 1.5, (1.65412, 39.7)),  # 10
        (57.419, 4.23, None),
        (0.0, 7.82, None),  # 12: stop
        (-19.812, 1.6, (1.80518, 25.4)),
        (162.417, 4.9, (1.83481, 42.7)),
        (-75.797, 0.2, None),  # 15
        (-470.465, 6.6, (1.7725, 49.6)),
        (-32.806, 0.2, None),
        (-154.187, 6.32, (1.7725, 49.6)),
        (-34.95, 4.33, None),
        (103.163, 3.1, (1.84666, 23.8)),  # 20
        (217.442, 2.0, (1.62041, 60.3)),
        (119.842, d22, None),
        (2574.05, 2.0, (1.883, 40.8)),
        (88.56, 6.33, (1.497, 81.5)),
        (-101.599, d25, None),  # 25
        (-115.563, 2.0, (1.90366, 31.3)),
        (-642.033, d27, None),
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
