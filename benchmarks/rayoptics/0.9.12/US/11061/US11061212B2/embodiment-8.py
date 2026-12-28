"""US11061212B2/embodiment-8: zoom lens, 31 elements, 6.5 to 195 mm, f/1.49 to 2.2. RayOptics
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
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d17, d24, d30, d35
    1: (6.5, 1.49, 40.24, 3.0, 211.92, 9.83, 1.0),
    2: (35.0, 1.5, 8.93, 94.38, 56.1, 42.89, 32.38),
    3: (195.0, 2.2, 1.62, 217.6, 6.15, 1.0, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 2.66275e-07, 1.16139e-10, -6.58888e-14, -4.28173e-17, 1.06894e-20),
    34: (0.0, -3.12379e-08, -8.29131e-10, 1.77347e-12, -1.73507e-15, 6.22006e-19),
}  # fmt: skip


def rows(d17, d24, d30, d35):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2165.673, 4.7, (1.7725, 49.6)),  # 1
        (158.219, 36.35, None),
        (-312.199, 4.5, (1.55, 56.8)),
        (534.879, 0.15, None),
        (307.958, 9.28, (1.71736, 29.5)),  # 5
        (787.319, 10.0, None),
        (-1619.186, 14.0, (1.497, 81.5)),
        (-254.291, 0.2, None),
        (3542.539, 4.4, (1.80518, 25.4)),
        (309.658, 15.0, (1.497, 81.5)),  # 10
        (-564.751, 43.18, None),
        (499.717, 17.08, (1.497, 81.5)),
        (-277.071, 0.15, None),
        (433.388, 12.43, (1.43875, 94.9)),
        (-658.639, 0.15, None),  # 15
        (329.715, 8.64, (1.59522, 67.7)),
        (1546.906, d17, None),
        (557.32, 1.5, (1.7725, 49.6)),
        (87.579, 5.64, None),
        (294.422, 1.5, (1.72916, 54.7)),  # 20
        (34.832, 10.46, (1.84666, 23.8)),
        (96.973, 6.11, None),
        (-172.038, 1.5, (1.7725, 49.6)),
        (86.173, d24, None),
        (648.219, 6.25, (1.62041, 60.3)),  # 25
        (-149.541, 0.15, None),
        (124.119, 11.11, (1.48749, 70.2)),
        (-83.769, 0.09, None),
        (-89.892, 1.6, (1.80518, 25.4)),
        (-238.597, d30, None),  # 30
        (85.859, 1.6, (1.80518, 25.4)),
        (56.727, 9.3, (1.48749, 70.2)),
        (372.381, 0.15, None),
        (89.487, 7.65, (1.62041, 60.3)),
        (-557.289, d35, None),  # 35
        (0.0, 2.98, None),  # 36: stop
        (-68.395, 1.4, (1.788, 47.4)),
        (23.177, 7.31, (1.85478, 24.8)),
        (-51.895, 1.4, (1.788, 47.4)),
        (74.641, 5.93, None),  # 40
        (-40.959, 19.74, (1.7725, 49.6)),
        (104.155, 8.4, None),
        (-228.581, 1.5, (1.53775, 74.7)),
        (95.747, 8.29, (1.64, 60.1)),
        (-40.078, 0.2, None),  # 45
        (450.134, 1.5, (2.001, 29.1)),
        (43.856, 7.73, (1.51633, 64.1)),
        (-141.039, 0.2, None),
        (82.549, 7.0, (1.497, 81.5)),
        (-77.885, 0.2, None),  # 50
        (45.975, 8.95, (1.43875, 94.9)),
        (-67.784, 1.0, None),
        (-105.642, 1.5, (2.00069, 25.5)),
        (85.576, 5.0, (1.85896, 22.7)),
        (-136.297, 8.0, None),  # 55
        (0.0, 33.0, (1.61, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 10.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
