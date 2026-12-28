"""US11698517B2/table-1: zoom lens, 20 elements, 72.08 to 157.13 mm, f/4.6 to 5.7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d16, d27, d31, d36, d38
    1: (72.08, 4.6, 17.2, 1e10, 4.77, 26.036, 3.798, 22.54, 40.573, 0.999554),
    2: (135.0, 5.2, 9.1, 1e10, 37.655, 13.284, 7.09, 19.248, 53.325, 0.998532),
    3: (291.32, 5.7, 4.2, 1e10, 73.817, 2.046, 6.039, 20.299, 64.563, 0.995458),
    4: (67.32, 4.6, 17.3, 709.31, 4.77, 26.036, 5.034, 21.304, 40.573, 0.997342),
    5: (110.85, 5.2, 9.1, 676.42, 37.655, 13.284, 10.603, 15.735, 53.325, 0.99583),
    6: (157.13, 5.7, 4.4, 640.26, 73.817, 2.046, 18.55, 7.788, 64.563, 0.990068),
}


def rows(d5, d16, d27, d31, d36, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.253, 5.4, (1.48749, 70.2)),  # 1
        (1397.368, 0.2, None),
        (100.745, 1.95, (1.834, 37.2)),
        (56.982, 7.7, (1.497, 81.6)),
        (585.095, d5, None),  # 5
        (-141.62, 0.96, (1.6516, 58.5)),
        (32.543, 1.4, None),
        (32.259, 2.15, (1.84666, 23.8)),
        (50.42, 3.244, None),
        (1510.48, 2.7, (1.91082, 35.2)),  # 10
        (-54.493, 0.2, None),
        (417.468, 1.2, (1.834, 37.2)),
        (22.174, 4.09, (1.76182, 26.5)),
        (70.614, 3.49, None),
        (-28.047, 1.2, (1.834, 37.2)),  # 15
        (-122.178, d16, None),
        (0.0, 1.8, None),  # 17: stop
        (238.169, 3.0, (1.804, 46.5)),
        (-63.599, 0.2, None),
        (41.342, 6.2, (1.497, 81.6)),  # 20
        (-41.342, 1.2, (2.001, 29.1)),
        (-303.653, 18.383, None),
        (84.166, 1.2, (2.001, 29.1)),
        (35.196, 5.7, (1.48749, 70.2)),
        (-75.219, 0.2, None),  # 25
        (65.603, 3.2, (1.91082, 35.2)),
        (-332.779, d27, None),
        (-875.66, 2.13, (1.84666, 23.8)),
        (-54.081, 1.98, None),
        (-51.289, 0.8, (1.7725, 49.6)),  # 30
        (32.834, d31, None),
        (-27.29, 1.3, (1.48749, 70.2)),
        (-45.252, 0.2, None),
        (56.317, 5.9, (1.57501, 41.5)),
        (-58.451, 1.2, (1.90366, 31.3)),  # 35
        (-368.732, d36, None),
        (0.0, 1.5, (1.51633, 64.1)),
        (0.0, d38, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
