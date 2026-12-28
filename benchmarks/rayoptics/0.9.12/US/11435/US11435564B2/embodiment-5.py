"""US11435564B2/embodiment-5: zoom lens, 24 elements, 18.6 to 34 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d16, d24, d27, d30
    1: (18.6, 2.9, 49.31, 1.0, 17.33, 0.59, 21.34),
    2: (25.0, 2.9, 40.87, 18.73, 4.65, 4.92, 11.96),
    3: (34.0, 2.9, 32.47, 34.49, 2.0, 1.3, 2.47),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.60605e-06, -2.43862e-09, 1.65832e-12, -6.46105e-16, 2.41181e-19, -9.69561e-23, 1.48551e-26),
    8: (0.0, 5.88112e-07, -1.21534e-09, -1.57029e-12, 1.79328e-15, -9.42142e-19, 0.0, 0.0),
    29: (0.0, -3.69192e-06, -4.3576e-10, 2.71966e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d16, d24, d27, d30):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.862, 2.4, (1.76385, 48.5)),  # 1
        (25.512, 18.09, None),
        (-90.338, 1.65, (1.76385, 48.5)),
        (43.377, 5.26, None),
        (65.759, 7.63, (1.85478, 24.8)),  # 5
        (-328.127, 1.5, None),
        (503.309, 6.73, (1.53775, 74.7)),
        (-74.589, 4.33, None),
        (-161.818, 1.5, (1.8, 29.8)),
        (47.169, 11.1, (1.497, 81.5)),  # 10
        (-217.018, 0.27, None),
        (82.098, 2.0, (1.834, 37.2)),
        (36.107, 12.3, (1.58913, 61.1)),
        (-662.386, 0.2, None),
        (99.199, 10.33, (1.76385, 48.5)),  # 15
        (-77.444, d16, None),
        (108.594, 1.1, (1.83481, 42.7)),
        (27.864, 4.01, None),
        (-122.364, 1.0, (1.497, 81.5)),
        (73.758, 0.2, None),  # 20
        (38.321, 3.41, (2.001, 29.1)),
        (1409.012, 2.66, None),
        (-65.791, 1.0, (1.76385, 48.5)),
        (95.286, d24, None),
        (-351.921, 1.0, (1.8919, 37.1)),  # 25
        (219.982, 1.27, (1.71736, 29.5)),
        (880.637, d27, None),
        (0.0, 1.83, None),  # 28: stop
        (47.118, 3.62, (1.6968, 55.5)),
        (-388.017, d30, None),  # 30
        (122.584, 4.9, (1.76385, 48.5)),
        (-82.436, 11.27, None),
        (58.602, 6.74, (1.51742, 52.4)),
        (-41.831, 1.2, (2.00069, 25.5)),
        (42.11, 0.2, None),  # 35
        (27.618, 8.87, (1.59522, 67.7)),
        (-50.372, 0.54, None),
        (-274.585, 1.2, (2.00069, 25.5)),
        (21.399, 8.69, (1.92286, 18.9)),
        (-88.829, 2.0, None),  # 40
        (-139.461, 7.29, (1.497, 81.5)),
        (-16.982, 1.1, (2.0033, 28.3)),
        (-72.131, 29.39, None),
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
