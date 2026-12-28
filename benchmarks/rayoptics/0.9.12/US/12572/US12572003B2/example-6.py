"""US12572003B2/example-6: zoom lens, 26 elements, 25 to 500 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d15, d24, d27
    1: (25.0, 2.9, 12.41, 6.47, 77.22, 22.68),
    2: (111.8, 2.9, 2.82, 68.17, 10.98, 27.21),
    3: (500.0, 5.0, 0.63, 93.79, 10.62, 1.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, 8.4256e-08, -9.8353e-10, -1.22888e-12, -1.0868e-15),
}  # fmt: skip


def rows(d15, d24, d27):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (185.821, 7.79, (1.48749, 70.2)),  # 1
        (1166.517, 0.19, None),
        (330.351, 4.0, (1.6968, 55.5)),
        (111.661, 11.44, (1.43875, 94.9)),
        (805.025, 0.14, None),  # 5
        (135.575, 7.21, (1.43387, 95.1)),
        (333.65, 19.85, None),
        (130.051, 6.77, (1.43875, 94.9)),
        (357.802, 2.0, (1.6779, 55.3)),
        (76.721, 1.13, None),  # 10
        (76.22, 13.23, (1.497, 81.5)),
        (2654.533, 2.0, (1.64, 60.1)),
        (231.532, 2.11, None),
        (122.077, 9.15, (1.59522, 67.7)),
        (656.396, d15, None),  # 15
        (297.239, 0.9, (1.75106, 43.1)),
        (22.902, 3.98, None),
        (-1201.004, 5.69, (1.738, 32.3)),
        (-18.272, 0.8, (1.6993, 51.1)),
        (44.545, 0.5, None),  # 20
        (30.116, 3.08, (1.673, 38.3)),
        (155.852, 2.08, None),
        (-40.686, 0.8, (1.7115, 47.4)),
        (-62.384, d24, None),
        (-42.512, 0.8, (1.717, 47.9)),  # 25
        (39.139, 2.49, (1.84666, 23.8)),
        (192.345, d27, None),
        (0.0, 0.5, None),  # 28: stop
        (65.981, 7.52, (1.59522, 67.7)),
        (-42.115, 0.09, None),  # 30
        (1154.725, 6.6, (1.43875, 94.7)),
        (-26.504, 0.9, (1.8061, 40.9)),
        (-130.184, 0.15, None),
        (0.0, 30.45, None),
        (0.0, 3.45, None),  # 35
        (32.676, 7.69, (1.43875, 94.7)),
        (716.447, 12.05, None),
        (87.415, 3.58, (1.43875, 94.7)),
        (-43.098, 1.92, None),
        (-38.367, 2.0, (1.6516, 58.5)),  # 40
        (15.124, 5.52, (1.60342, 38)),
        (22.439, 2.09, None),
        (22.339, 7.03, (1.56732, 42.8)),
        (-53.919, 1.57, None),
        (46.622, 3.6, (1.54072, 47.2)),  # 45
        (-24.93, 0.8, (1.85026, 32.3)),
        (77.632, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 8.94, None),  # 50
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
