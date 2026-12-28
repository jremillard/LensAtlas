"""US11137586B2/embodiment-7: zoom lens, 25 elements, 10 to 400 mm, f/2.1 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d13, d19, d21, d24, d28
    1: (10.0, 2.1, 28.81, 0.48, 4.06, 123.36, 14.95, 5.61),
    2: (65.0, 2.09, 4.84, 92.42, 8.29, 16.81, 27.67, 3.26),
    3: (400.0, 4.0, 0.79, 121.54, 3.8, 16.94, 1.8, 4.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-6773710000000000.0, -3.77917e-06, -3.26883e-09, -1.3112e-11),
}  # fmt: skip


def rows(d13, d19, d21, d24, d28):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-359.39541, 2.5, (1.756998, 47.82)),  # 1
        (396.5973, 3.48827, None),
        (3117.01401, 2.5, (1.800999, 34.97)),
        (428.50284, 10.30551, (1.53775, 74.7)),
        (-298.82473, 0.2, None),  # 5
        (308.22527, 11.08859, (1.43387, 95.1)),
        (-319.83576, 9.00507, None),
        (206.78083, 7.06825, (1.43387, 95.1)),
        (902.40762, 0.2, None),
        (165.75914, 8.02404, (1.43387, 95.1)),  # 10
        (654.0641, 0.2, None),
        (127.26368, 8.35035, (1.43875, 94.66)),
        (366.19607, d13, None),
        (145.26698, 1.0, (1.882997, 40.76)),
        (20.06738, 8.38561, None),  # 15
        (-71.49829, 0.9, (1.816, 46.62)),
        (143.171, 0.7, None),
        (64.30732, 6.38901, (1.808095, 22.76)),
        (-50.80997, d19, None),
        (-58.23395, 1.5, (1.816, 46.62)),  # 20
        (-1675656.6535, d21, None),
        (-45.236, 1.3, (1.729157, 54.68)),
        (72.15046, 3.80394, (1.84666, 23.78)),
        (21853.29495, d24, None),
        (-222.66178, 4.62793, (1.607379, 56.81)),  # 25
        (-52.20061, 0.15, None),
        (163.221, 4.61915, (1.518229, 58.9)),
        (-121.1114, d28, None),
        (0.0, 1.0, None),  # 29: stop
        (40.23219, 8.82919, (1.48749, 70.23)),  # 30
        (-88.68244, 1.5, (1.800999, 34.97)),
        (337.95041, 0.15, None),
        (24.49251, 7.8171, (1.48749, 70.23)),
        (147.58114, 1.5, (1.882997, 40.76)),
        (22.56434, 39.7, None),  # 35
        (507.25144, 5.75009, (1.575006, 41.5)),
        (-36.97174, 0.2, None),
        (113.61656, 1.2, (1.816, 46.62)),
        (19.50969, 8.03088, (1.517417, 52.43)),
        (-93.99984, 0.2, None),  # 40
        (26.83452, 5.64769, (1.496999, 81.54)),
        (-141.82981, 1.2, (1.882997, 40.76)),
        (32.89802, 1.0, None),
        (19.84821, 2.85682, (1.517417, 52.43)),
        (34.69, 3.8, None),  # 45
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.5168, 64.17)),
        (0.0, 8.9, None),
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
