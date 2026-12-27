"""US9523843B2/table-7: zoom lens, 21 elements, 18.524 to 291.217 mm, f/3.61 to 5.9. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d29, d36
    1: (18.52363, 3.60558, 38.89095, 2.157, 33.8014, 3.4565, 10.5868, 39.442488),
    2: (104.52143, 5.69344, None, 53.2565, 11.3135, 11.6017, 2.4416, 71.575214),
    3: (291.21725, 5.89616, None, 76.9496, 2.0, 13.0433, 1.0, 83.101164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.1335e-06, 4.7308e-10, -3.405e-11, 1.1662e-13),
    24: (0.0, 5.2403e-06, -2.0073e-09, 0.0, 0.0),
    30: (0.0, -1.5402e-05, 1.695e-09, 1.3449e-11, -2.0722e-13),
}  # fmt: skip


def rows(d5, d15, d23, d29, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (186.5996, 2.2, (1.834, 37.17)),  # 1
        (69.089, 8.8, (1.49782, 82.56)),
        (-494.44545, 0.1, None),
        (73.40222, 6.45, (1.59319, 67.87)),
        (2016.7116, d5, None),  # 5
        (84.85, 0.1, (1.55389, 38.09)),
        (74.02192, 1.2, (1.83481, 42.72)),
        (17.09747, 6.95, None),
        (-37.9797, 1.0, (1.816, 46.63)),
        (77.67127, 0.15, None),  # 10
        (36.26557, 5.3, (1.78472, 25.68)),
        (-36.26557, 0.8, None),
        (-25.69642, 1.0, (1.816, 46.63)),
        (66.083, 2.05, (1.80809, 22.79)),
        (-666.70366, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (68.30727, 3.4, (1.59319, 67.87)),
        (-47.99596, 0.1, None),
        (68.52367, 2.45, (1.48749, 70.45)),
        (-136.98392, 0.1, None),  # 20
        (46.52671, 4.2, (1.48749, 70.45)),
        (-36.164, 1.0, (1.80809, 22.79)),
        (-202.95328, d23, None),
        (-55.0984, 0.2, (1.55389, 38.09)),
        (-57.24715, 0.9, (1.6968, 55.52)),  # 25
        (28.151, 2.15, (1.72825, 28.46)),
        (87.70856, 4.35, None),
        (-26.69877, 1.0, (1.72916, 54.66)),
        (-76.47707, d29, None),
        (-333.895, 4.65, (1.58913, 61.18)),  # 30
        (-24.64395, 0.1, None),
        (31.19625, 5.85, (1.48749, 70.45)),
        (-43.38887, 1.45, None),
        (-109.71645, 1.0, (1.883, 40.77)),
        (20.2992, 5.3, (1.54814, 45.79)),  # 35
        (-808.81321, d36, None),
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
