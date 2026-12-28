"""US11953662B2/table-34: zoom lens, 21 elements, 154.5 to 179.13 mm, f/5 to 7.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d19, d29, d34, d39, d41
    1: (154.5, 5.0, 7.7, 1e10, 47.837, 32.302, 30.133, 14.688, 54.513, 0.99218),
    2: (250.0, 6.0, 4.8, 1e10, 72.406, 20.542, 16.429, 12.832, 81.833, 0.983591),
    3: (582.0, 6.4, 2.1, 1e10, 127.028, 3.5, 22.992, 1.998, 103.146, 0.970355),
    4: (119.14, 4.9, 7.8, 594.1, 47.837, 32.302, 30.133, 21.642, 47.559, 0.993603),
    5: (158.39, 6.3, 4.5, 569.6, 72.406, 20.542, 16.429, 23.908, 70.757, 0.98489),
    6: (179.13, 7.6, 1.6, 515.0, 127.028, 3.5, 22.992, 39.699, 65.445, 0.97602),
}


def rows(d6, d19, d29, d34, d39, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (455.412, 3.0, (1.834, 37.3)),  # 1
        (171.265, 0.46, None),
        (182.703, 9.8, (1.437, 95.1)),
        (-475.113, 0.15, None),
        (140.924, 9.8, (1.497, 81.6)),  # 5
        (26475.675, d6, None),
        (188.045, 4.35, (1.80518, 25.4)),
        (2843.567, 20.253, None),
        (-329.879, 1.5, (1.91082, 35.2)),
        (57.267, 3.923, None),  # 10
        (54.64, 3.7, (1.84666, 23.8)),
        (260.362, 6.092, None),
        (168.015, 3.0, (1.56732, 42.8)),
        (-146.861, 1.808, None),
        (-173.534, 1.4, (2.001, 29.1)),  # 15
        (106.849, 4.1, None),
        (-78.053, 1.4, (1.717, 47.9)),
        (40.815, 3.3, (1.85025, 30)),
        (136.817, d19, None),
        (161.369, 3.873, (1.8044, 39.6)),  # 20
        (-93.526, 0.15, None),
        (84.937, 5.004, (1.497, 81.6)),
        (-59.753, 1.0, (1.90366, 31.3)),
        (559.262, 0.15, None),
        (34.934, 4.206, (1.5941, 60.5)),  # 25
        (70.439, 2.455, None),
        (52.295, 1.0, (1.72916, 54.1)),
        (32.475, 5.761, None),
        (0.0, d29, None),  # 29: stop
        (144.714, 4.15, (1.53775, 74.7)),  # 30
        (-34.522, 1.0, (1.90043, 37.4)),
        (-63.102, 0.15, None),
        (59.095, 2.57, (1.72916, 54.7)),
        (309.511, d34, None),
        (85.173, 1.0, (1.8707, 40.7)),  # 35
        (28.32, 8.33, None),
        (-89.733, 1.0, (1.497, 81.6)),
        (31.692, 4.059, (1.68893, 31.1)),
        (-879.779, d39, None),
        (0.0, 1.5, (1.51633, 64.1)),  # 40
        (0.0, d41, None),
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
    # From surface 39, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[38:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
