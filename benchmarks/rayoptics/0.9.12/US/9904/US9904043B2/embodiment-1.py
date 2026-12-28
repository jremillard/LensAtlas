"""US9904043B2/embodiment-1: zoom lens, 21 elements, 19 to 90 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d15, d22, d23, d25, d30
    1: (19.0, 4.0, 39.3, 0.96, 30.43, 9.15, 24.43, 1.76),
    2: (40.0, 4.0, 21.24, 20.17, 11.22, 11.65, 12.71, 10.97),
    3: (90.0, 4.0, 9.8, 29.68, 1.7, 1.71, 2.02, 31.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.63182, 8.41422e-08, 4.0532e-11, -6.76543e-13),
    16: (0.0, 2.77839e-07, -1.12528e-09, -1.24698e-12),
    25: (0.0, 6.24439e-06, 6.92935e-10, 1.01985e-12),
}  # fmt: skip


def rows(d15, d22, d23, d25, d30):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.521, 2.7, (1.7725, 49.6)),  # 1
        (30.315, 14.58, None),
        (-63.571, 1.98, (1.7725, 49.6)),
        (199.025, 3.89, None),
        (74.494, 3.29, (1.89286, 20.4)),  # 5
        (115.023, 2.02, None),
        (116.955, 7.83, (1.62041, 60.3)),
        (-78.664, 0.2, None),
        (81.511, 1.89, (1.85478, 24.8)),
        (36.329, 6.64, (1.497, 81.5)),  # 10
        (331.011, 3.24, None),
        (115.367, 4.63, (1.59522, 67.7)),
        (-164.145, 0.18, None),
        (63.769, 4.6, (1.76385, 48.5)),
        (875.792, d15, None),  # 15
        (184.662, 1.26, (1.883, 40.8)),
        (25.638, 3.57, None),
        (-158.203, 1.08, (1.59522, 67.7)),
        (28.243, 3.98, (1.85478, 24.8)),
        (-926.47, 3.0, None),  # 20
        (-40.093, 1.08, (1.76385, 48.5)),
        (-458.726, d22, None),
        (0.0, d23, None),  # 23: stop
        (37.25, 4.66, (1.59522, 67.7)),
        (133.331, d25, None),  # 25
        (118.893, 5.48, (1.497, 81.5)),
        (-53.6, 0.18, None),
        (40.924, 1.49, (2.001, 29.1)),
        (26.603, 4.13, (1.497, 81.5)),
        (116.236, d30, None),  # 30
        (40.142, 2.87, (1.95906, 17.5)),
        (95.191, 1.49, (2.00069, 25.5)),
        (33.561, 4.2, None),
        (-770.312, 3.44, (1.48749, 70.2)),
        (-41.561, 0.18, None),  # 35
        (395.833, 6.22, (1.497, 81.5)),
        (-24.801, 1.68, (1.95375, 32.3)),
        (-124.306, 45.29, None),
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
