"""US9316821B2/embodiment-1: zoom lens, 11 elements, 4.87 to 18.504 mm, f/1.44 to 2.3. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d20, d22
    1: (4.8696, 1.44202, 43.0143, 0.5, 29.3406, 3.806, 1.6159, 1.932693),
    2: (9.3938, 1.77795, None, 12.1232, 10.2534, 6.9419, 2.5847, 1.958515),
    3: (18.5044, 2.29525, None, 34.9683, 0.7, 12.9755, 3.7048, 1.922168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.17088e-05, 3.37962e-07, -2.37415e-09, 5.49658e-12),
    4: (0.0, -3.60222e-05, -3.52002e-07, 1.10512e-08, -1.13987e-10),
    9: (-0.032076, -3.26994e-05, 5.37156e-07, -2.13251e-08, 7.20991e-10),
    10: (0.0, 7.55776e-05, 2.05054e-07, 6.35669e-09, 4.11386e-10),
    18: (0.0, 2.96162e-05, 1.74765e-08, 2.91123e-08, -5.91345e-10),
    20: (0.0, 2.45591e-05, -1.81779e-06, 9.00675e-08, -1.89123e-09),
    21: (0.0, -1.78372e-04, 1.46658e-05, -6.60227e-07, 9.18649e-09),
}  # fmt: skip


def rows(d2, d8, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (216.757, 2.857, (1.48749, 70.4)),  # 1
        (-133.711, d2, None),
        (88.171, 0.75, (1.77448, 48.4)),
        (11.073, 6.173, None),
        (-33.65, 0.5, (1.51377, 61.2)),  # 5
        (40.249, 0.15, None),
        (24.489, 2.5, (2.00272, 19.3)),
        (64.556, d8, None),
        (10.525, 2.795, (1.88589, 39.4)),
        (92.211, 0.15, None),  # 10
        (10.605, 1.859, (1.7447, 51.5)),
        (36.567, 0.5, (1.83644, 22)),
        (6.742, 2.177, None),
        (0.0, 0.953, None),  # 14: stop
        (144.002, 1.0, (1.74316, 25.2)),  # 15
        (14.924, 0.75, None),
        (14.324, 1.776, (1.79542, 46.5)),
        (-39.442, d18, None),
        (12.541, 3.0, (1.80271, 46)),
        (42.533, d20, None),  # 20
        (-40.657, 0.75, (1.62804, 33.3)),
        (182.592, d22, None),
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
