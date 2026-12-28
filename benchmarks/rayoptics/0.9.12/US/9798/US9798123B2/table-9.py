"""US9798123B2/table-9: zoom lens, 16 elements, 18.54 to 194 mm, f/3.6 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (18.54, 3.6, 39.4, 2.205, 24.656, 2.665, 7.64, 38.405398),
    2: (50.71, 4.8, 15.3, 26.783, 12.306, 3.038, 3.596, 61.115834),
    3: (194.0, 6.3, 4.1, 51.799, 2.0, 3.022, 2.0, 89.331264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.177e-05, 2.828e-09, 0.0, 0.0),
    24: (0.0, -2.175e-05, 4.22e-08, -1.076e-09, 0.0),
    25: (0.0, 1.317e-05, 4.759e-08, -8.808e-10, -3.995e-13),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.45, 1.96, (1.85478, 24.8)),  # 1
        (61.367, 8.225, (1.497, 81.6)),
        (-4190.847, 0.1, None),
        (60.029, 5.948, (1.7432, 49.3)),
        (222.877, d5, None),  # 5
        (53.278, 1.3, (1.83481, 42.7)),
        (14.574, 6.374, None),
        (-39.158, 1.5, (1.83481, 42.7)),
        (31.847, 0.1, None),
        (25.689, 5.694, (1.84666, 23.8)),  # 10
        (-57.592, 1.184, None),
        (-23.847, 0.8, (1.804, 46.6)),
        (56.234, 2.474, (1.84666, 23.8)),
        (-263.337, d14, None),
        (0.0, 2.779, None),  # 15: stop
        (16.66, 3.943, (1.55332, 71.7)),
        (88.163, 0.1, None),
        (23.945, 1.0, (1.883, 40.8)),
        (11.497, 5.375, (1.497, 81.6)),
        (-68.734, d20, None),  # 20
        (-30.574, 1.26, (1.741, 52.7)),
        (18.594, 3.306, (1.883, 40.8)),
        (1646.635, d23, None),
        (49.347, 5.057, (1.4971, 81.6)),
        (-24.804, 0.1, None),  # 25
        (232.936, 4.651, (1.64769, 33.8)),
        (-21.935, 1.0, (1.85026, 32.3)),
        (116.467, d28, None),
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
