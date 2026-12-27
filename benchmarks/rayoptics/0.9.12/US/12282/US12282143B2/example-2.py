"""US12282143B2/example-2: zoom lens, 15 elements, 18.546 to 116.838 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d28
    1: (18.546, 4.12, 42.0, 1.001, 28.385, 1.0, 19.505, 18.257),
    2: (116.838, 4.12, None, 34.898, 3.02, 8.824, 19.834, 12.797),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (-586.80946, 0.0, 7.2869982e-05, 0.0, -2.1105147e-06, 0.0, 4.7319661e-08, 0.0, -7.9513628e-10, 0.0, 9.393489e-12, 0.0, -7.4102362e-14, 0.0, 3.6783833e-16, 0.0, -1.0327838e-18, 0.0, 1.2461383e-21),
    7: (-0.09720543, 0.0, 6.2579184e-05, 0.0, -8.3599782e-07, 0.0, -8.0795716e-08, 0.0, 5.9315217e-09, 0.0, -2.005024e-10, 0.0, 3.9039118e-12, 0.0, -4.4501804e-14, 0.0, 2.7553203e-16, 0.0, -7.1506946e-19),
    15: (0.4814848, -2.6516589e-06, -9.232855e-07, -2.9188569e-05, 1.6267901e-05, -4.0389732e-06, 2.4477623e-07, 9.0464664e-08, -1.6990822e-08, -2.4534913e-10, 3.0825088e-10, -2.3134201e-11, -7.8884947e-13, 1.6292002e-13, -5.4632706e-15, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 0.0, 5.3950544e-05, -1.3977719e-05, 1.0144728e-05, -3.982888e-06, 8.7491995e-07, -8.8643972e-08, -2.9596556e-09, 2.0443076e-09, -2.8803981e-10, 2.5839721e-11, -1.8603752e-12, 9.7346637e-14, -2.4344642e-15, 0.0, 0.0, 0.0, 0.0),
    23: (194.41379, 0.0, 1.0803973e-05, 0.0, -2.4931445e-07, 0.0, 9.6772854e-09, 0.0, -9.2421978e-11, 0.0, -1.5910064e-12, 0.0, 4.8091291e-14, 0.0, -4.7819912e-16, 0.0, 2.1682041e-18, 0.0, -3.7741189e-21),
    24: (0.0369147, 0.0, 2.4090683e-05, 0.0, 2.5202835e-07, 0.0, -1.7409986e-08, 0.0, 6.4158879e-10, 0.0, -1.2426583e-11, 0.0, 1.3729067e-13, 0.0, -8.6371114e-16, 0.0, 2.8638107e-18, 0.0, -3.8577185e-21),
}  # fmt: skip


def rows(d5, d13, d19, d22, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.49459, 2.44, (1.92286, 20.89)),  # 1
        (53.32141, 7.228, (1.59283, 68.63)),
        (4908.34662, 0.12, None),
        (44.975, 4.531, (1.77535, 50.3)),
        (113.53122, d5, None),  # 5
        (225.30772, 0.906, (1.8061, 40.73)),
        (12.66457, 6.073, None),
        (-27.06597, 0.6, (1.77535, 50.3)),
        (51.04891, 0.388, None),
        (31.92519, 3.641, (1.84666, 23.79)),  # 10
        (-31.62573, 0.6, None),
        (-22.46651, 0.6, (1.883, 40.76)),
        (-78.30938, d13, None),
        (0.0, 3.833, None),  # 14: stop
        (18.55855, 5.369, (1.49648, 81.26)),  # 15
        (-49.05285, 1.242, None),
        (29.82673, 1.266, (1.91082, 35.25)),
        (12.94077, 7.069, (1.53775, 74.7)),
        (-24.2171, d19, None),
        (-79.33253, 1.98, (1.9032, 25.36)),  # 20
        (-18.68899, 1.009, (1.78604, 47.87)),
        (23.30363, d22, None),
        (-187.45092, 5.944, (1.58313, 59.46)),
        (-17.01137, 0.557, None),
        (-20.32248, 0.802, (1.99958, 25.02)),  # 25
        (-52.57788, 4.974, None),
        (-179.96729, 5.179, (1.53114, 49.29)),
        (-30.13613, d28, None),
        (0.0, 2.85, (1.51633, 64.14)),
        (0.0, 3.299, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
