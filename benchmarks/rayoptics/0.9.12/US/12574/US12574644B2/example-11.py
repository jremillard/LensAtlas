"""US12574644B2/example-11: zoom lens, 14 elements, 20.61 to 67.89 mm, f/4.12 to 4.14. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d19, d21, d25, d27
    1: (20.61, 4.12, 43.84, 0.8, 20.05, 3.69, 2.29, 12.01, 15.51),
    2: (35.77, 4.13, 31.14, 11.55, 10.07, 1.8, 2.0, 14.19, 27.03),
    3: (67.89, 4.14, 17.665, 33.18, 2.0, 1.2, 4.57, 12.23, 41.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.33601e-06, -9.43638e-08, 3.19056e-10, 3.5181e-13),
    7: (0.0, -2.37393e-06, -1.12512e-07, 3.66476e-10, 0.0),
    13: (0.0, -1.54686e-07, 2.4631e-08, 4.39748e-11, 0.0),
    14: (0.0, -2.16974e-06, 1.82551e-08, 2.59121e-11, -6.99778e-13),
    20: (0.0, -2.89996e-05, -1.98848e-09, -8.38739e-11, 0.0),
    21: (0.0, 3.89148e-05, -3.56449e-08, 1.48904e-10, 0.0),
    24: (0.0, 3.04171e-05, -1.22718e-07, 4.44147e-10, -6.10321e-13),
    25: (0.0, 3.04735e-05, -4.96099e-08, 1.76974e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d19, d21, d25, d27):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.992, 1.7, (1.86966, 20)),  # 1
        (59.539, 6.93, (1.72916, 54.7)),
        (606.557, d3, None),
        (102.401, 1.3, (1.7725, 49.6)),
        (14.527, 7.7, None),  # 5
        (-45.354, 1.0, (1.76802, 49.2)),
        (63.357, 0.2, None),
        (39.522, 4.17, (1.7651, 25.9)),
        (-46.114, 1.87, None),
        (-21.316, 1.0, (1.497, 81.6)),  # 10
        (-62.555, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (21.371, 6.7, (1.58151, 64.6)),
        (-97.562, 2.8, None),
        (41.556, 6.8, (1.497, 81.6)),  # 15
        (-15.675, 1.0, (1.95375, 32.3)),
        (-221.343, 1.81, None),
        (-27.907, 1.46, (1.497, 81.6)),
        (-43.623, d19, None),
        (26.707, 6.18, (1.4971, 81.6)),  # 20
        (-19.704, d21, None),
        (242.535, 2.38, (1.84666, 23.8)),
        (-55.745, 0.2, None),
        (-44.317, 1.0, (1.76802, 49.2)),
        (36.495, d25, None),  # 25
        (-21.191, 1.0, (1.497, 81.6)),
        (-33.0, d27, None),
        (0.0, 0.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
