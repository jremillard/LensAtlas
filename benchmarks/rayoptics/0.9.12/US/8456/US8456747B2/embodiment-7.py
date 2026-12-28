"""US8456747B2/embodiment-7: zoom lens, 23 elements, 11 to 385 mm, f/2.1 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d10, d14, d18, d21
    1: (11.0, 2.1, 26.57, 2.69, 1.56, 126.82, 8.97),
    2: (26.76, 2.09, 11.61, 56.9, 3.54, 64.7, 14.9),
    3: (65.08, 2.1, 4.83, 91.27, 1.8, 26.05, 20.91),
    4: (158.29, 2.09, 1.99, 111.52, 1.52, 6.84, 20.15),
    5: (385.0, 3.6, 0.82, 122.44, 1.56, 12.38, 3.65),
}


def rows(d10, d14, d18, d21):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (9481.631, 3.0, (1.83481, 42.7)),  # 1
        (188.27, 1.07, None),
        (187.729, 15.78, (1.43387, 95.1)),
        (-299.935, 11.15, None),
        (196.757, 8.21, (1.43387, 95.1)),  # 5
        (1586.014, 0.2, None),
        (158.068, 10.26, (1.43387, 95.1)),
        (1148.11, 0.2, None),
        (129.383, 9.29, (1.43387, 95.1)),
        (393.464, d10, None),  # 10
        (60.772, 1.0, (1.883, 40.8)),
        (25.525, 8.35, None),
        (-41.393, 0.9, (1.816, 46.6)),
        (70.252, d14, None),
        (57.029, 6.75, (1.80809, 22.8)),  # 15
        (-54.943, 1.5, None),
        (-47.597, 1.1, (1.816, 46.6)),
        (869.679, d18, None),
        (-47.569, 1.3, (1.717, 47.9)),
        (56.877, 5.89, (1.84649, 23.9)),  # 20
        (398.973, d21, None),
        (0.0, 4.05, None),  # 22: stop
        (226.671, 6.76, (1.60738, 56.8)),
        (-52.362, 0.15, None),
        (3180.721, 3.29, (1.51823, 58.9)),  # 25
        (-125.098, 0.35, None),
        (39.069, 9.43, (1.48749, 70.2)),
        (-98.064, 1.5, (1.834, 37.2)),
        (-2415.03, 0.15, None),
        (36.731, 8.31, (1.48749, 70.2)),  # 30
        (-86.274, 1.5, (1.883, 40.8)),
        (30.301, 50.0, None),
        (-120.629, 4.64, (1.51742, 52.4)),
        (-35.365, 2.54, None),
        (63.076, 1.2, (1.7859, 44.2)),  # 35
        (31.79, 6.5, (1.51742, 52.4)),
        (-109.65, 2.01, None),
        (76.161, 5.44, (1.51742, 52.4)),
        (-36.256, 1.2, (1.83481, 42.7)),
        (48.072, 0.67, None),  # 40
        (33.725, 4.04, (1.48749, 70.2)),
        (-964.584, 3.8, None),
        (0.0, 34.37, (1.60859, 46.4)),
        (0.0, 13.75, (1.5168, 64.2)),
        (0.0, 9.01, None),  # 45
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
