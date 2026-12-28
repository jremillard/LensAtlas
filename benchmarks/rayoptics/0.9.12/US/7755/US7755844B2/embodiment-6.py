"""US7755844B2/embodiment-6: zoom lens, 16 elements, 9.05 to 42.62 mm, f/2.76 to 5.39. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d36
    1: (9.05, 2.76, 45.125, 1.3, 19.2299, 3.7818, 2.5, 0.496639),
    2: (22.5194, 3.95, 20.64, 10.9538, 6.386, 1.9156, 17.2955, 0.487656),
    3: (35.8, 4.89, 13.31, 17.0431, 2.9793, 1.3026, 28.363, 0.479245),
    4: (42.62, 5.39, 11.23, 18.4328, 1.8692, 1.1078, 34.3155, 0.474301),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-2.5364, 2.7625e-04, -1.5905e-06, 1.2444e-08, -4.9169e-11),
    21: (-0.7634, -1.8454e-04, -1.7457e-06, 1.0063e-08, -2.9003e-10),
    23: (1.3774, 2.2614e-04, 1.4935e-06, -8.3472e-09, 3.0158e-10),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.973, 1.2, (1.92286, 20.88)),  # 1
        (26.0238, 4.39, (1.48749, 70.23)),
        (54.6598, 0.5, None),
        (37.7662, 2.81, (1.61772, 49.82)),
        (79.8887, d5, None),  # 5
        (76.4522, 1.0, (1.80139, 45.45)),
        (9.6752, 4.5, None),
        (-65.4551, 0.85, (1.7725, 49.6)),
        (18.604, 0.15, None),
        (18.3739, 3.78, (1.8081, 22.76)),  # 10
        (-57.054, 1.0, None),
        (-20.4219, 0.85, (1.755, 52.32)),
        (-42.0538, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (21.3394, 3.5, (1.61881, 63.85)),  # 15
        (-24.7537, 0.1, None),
        (96.0666, 2.39, (1.497, 81.54)),
        (-11.5845, 1.11, (1.883, 40.76)),
        (-61.3052, 1.75, None),
        (-8.3161, 0.95, (1.80139, 45.45)),  # 20
        (-11.9704, d21, None),
        (63.4775, 3.09, (1.61881, 63.85)),
        (-13.107, 0.5, None),
        (15.7383, 3.21, (1.603, 65.44)),
        (-19.8255, 0.95, (1.7725, 49.6)),  # 25
        (13.0577, d26, None),
        (39.4764, 2.37, (1.497, 81.54)),
        (-185.987, 1.17, None),
        (-135.3638, 0.85, (1.7432, 49.34)),
        (-500.0, 7.83, None),  # 30
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 35
        (0.0, d36, None),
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
