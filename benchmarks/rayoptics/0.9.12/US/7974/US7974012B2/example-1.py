"""US7974012B2/example-1: zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d26, d31
    1: (18.4, 3.5, 38.7, 1.814, 18.119, 2.471, 3.892, 40.001196),
    2: (55.0, 4.7, None, 23.307, 5.749, 4.753, 1.611, 60.991169),
    3: (102.5, 5.8, None, 31.451, 0.289, 5.363, 1.0, 82.307064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-47.1784, 2.7511e-05, -7.34e-08, 1.3187e-10, 5.4429e-14),
    21: (9.3116, 2.4342e-05, 2.4824e-08, 0.0, 0.0),
    31: (3.0858, 1.211e-05, -3.6707e-09, -4.2756e-11, -2.4115e-13),
}  # fmt: skip


def rows(d5, d14, d20, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (148.6804, 1.8, (1.84666, 23.78)),  # 1
        (53.5195, 6.9847, (1.672275, 56.45)),
        (1203.8588, 0.1, None),
        (45.7199, 4.415, (1.770984, 48.95)),
        (136.8162, d5, None),  # 5
        (87.1098, 0.2, (1.55389, 38.09)),
        (65.0, 1.0, (1.764943, 50.73)),
        (12.2656, 6.3636, None),
        (-29.343, 1.0, (1.833873, 42.62)),
        (36.0783, 0.6211, None),  # 10
        (29.3049, 5.2003, (1.847995, 23.07)),
        (-27.323, 1.0791, None),
        (-19.6728, 1.0028, (1.833079, 39.93)),
        (-72.9545, d14, None),
        (0.0, 1.1, None),  # 15: stop
        (31.0569, 1.75, (1.84666, 23.78)),
        (18.916, 4.1954, (1.519, 69.2)),
        (-28.5216, 0.2, None),
        (22.7713, 2.4518, (1.498, 82.49)),
        (172.4901, d20, None),  # 20
        (-47.0722, 0.15, (1.55389, 38.09)),
        (-44.0722, 1.0, (1.834, 37.16)),
        (14.9882, 3.0239, (1.805181, 25.43)),
        (182.1551, 4.8081, None),
        (-16.4968, 1.0, (1.818577, 43.03)),  # 25
        (-34.2785, d26, None),
        (61.8619, 5.5935, (1.538373, 65.57)),
        (-19.6512, 0.7, None),
        (50.3975, 7.5, (1.48749, 70.41)),
        (-15.1843, 1.4, (1.8061, 40.78)),  # 30
        (-55.8591, d31, None),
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
