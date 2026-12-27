"""US8736968B2/example-7: zoom lens, 20 elements, 28.8 to 292 mm, f/3.6 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d23, d28, d35
    1: (28.8, 3.6, 38.3, 2.025, 29.61, 2.683, 7.07, 38.460254),
    2: (95.2, 5.5, None, 37.999, 13.247, 7.326, 2.427, 61.652381),
    3: (292.0, 6.0, None, 65.479, 1.208, 8.459, 1.293, 76.606357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3.881, 5.5213e-07, -3.4799e-09, -1.0831e-11, 8.3083e-14),
    27: (-0.3867, 3.3743e-06, 1.0271e-08, 0.0, 0.0),
    34: (-0.1912, -6.7721e-06, 1.472e-08, -2.0115e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d23, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (138.8204, 1.0, (1.85026, 32.35)),  # 1
        (69.6255, 9.9, (1.49782, 82.52)),
        (-1121.4726, 0.1, None),
        (66.5234, 6.5, (1.603, 65.47)),
        (364.228, d5, None),  # 5
        (77.5565, 0.101, (1.55389, 38.09)),
        (69.1985, 1.003, (1.804, 46.58)),
        (17.7505, 7.303, None),
        (-45.2772, 1.0, (1.816, 46.63)),
        (64.3914, 0.149, None),  # 10
        (34.694, 4.7, (1.84666, 23.77)),
        (-46.1405, 1.178, None),
        (-27.3129, 1.0, (1.816, 46.63)),
        (-2388.7913, d14, None),
        (0.0, 0.5, None),  # 15: stop
        (240.3547, 2.7, (1.618, 63.38)),
        (-48.3097, 0.1, None),
        (32.2344, 4.0, (1.603, 65.47)),
        (-65.8684, 1.0, (1.85026, 32.35)),
        (163.3971, 0.3, None),  # 20
        (28.9156, 1.5, (1.85026, 32.35)),
        (16.0863, 5.7, (1.5168, 64.12)),
        (-90.6196, d23, None),
        (-353.6058, 1.0, (1.7725, 49.61)),
        (13.7394, 2.967, (1.801, 34.96)),  # 25
        (49.7586, 5.375, None),
        (-18.4961, 1.0, (1.72916, 54.66)),
        (-30.5221, d28, None),
        (258.3375, 5.299, (1.5168, 64.12)),
        (-21.7751, 0.1, None),  # 30
        (71.6589, 6.791, (1.51823, 58.89)),
        (-19.3953, 1.0, (1.816, 46.63)),
        (-37.156, 1.917, None),
        (-22.1994, 1.0, (1.79668, 45.34)),
        (-69.8232, d35, None),  # 35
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
