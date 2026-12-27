"""US9172882B2/embodiment-4: zoom lens, 24 elements, 1 to 2.7 mm, f/4.01 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d29, d31, d37, d39
    1: (0.9998, 4.0055, 17.0465, 0.0409, 0.5969, 0.2428, 0.0569, 0.1802, 0.0138, 0.631014),
    2: (1.6429, 5.00777, None, 0.3381, 0.2997, 0.1311, 0.0685, 0.1686, 0.1243, 0.631267),
    3: (2.6998, 5.52762, None, 0.6239, 0.0139, 0.0138, 0.2228, 0.0143, 0.2397, 0.631478),
}


def rows(d5, d11, d20, d29, d31, d37, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.8835, 0.0971, (1.59349, 67)),  # 1
        (-108.8953, 0.0131, None),
        (1.0289, 0.0277, (1.90366, 31.3)),
        (0.7925, 0.1665, (1.437, 95.1)),
        (7.2839, d5, None),  # 5
        (5.7706, 0.0142, (1.90366, 31.3)),
        (0.4331, 0.0001, (1.56732, 42.8)),
        (0.4331, 0.0605, (1.94595, 18)),
        (0.8616, 0.0617, None),
        (-1.2434, 0.0166, (1.618, 63.4)),  # 10
        (3.9034, d11, None),
        (0.9673, 0.0306, (2.001, 29.1)),
        (-2.5519, 0.0807, None),
        (-1.6646, 0.0111, (1.94595, 18)),
        (5.0104, 0.0164, None),  # 15
        (0.0, 0.0578, None),  # 16: stop
        (-0.4464, 0.0176, (1.84666, 23.8)),
        (-1.4934, 0.0001, (1.56732, 42.8)),
        (-1.4934, 0.0677, (1.80518, 25.5)),
        (-0.5171, d20, None),  # 20
        (81.1697, 0.0139, (2.00069, 25.5)),
        (0.6301, 0.0001, (1.56732, 42.8)),
        (0.6301, 0.0456, (1.60625, 63.7)),
        (-0.9376, 0.023, None),
        (1.3148, 0.0406, (2.001, 29.1)),  # 25
        (-2.3559, 0.0365, None),
        (-2.0215, 0.0647, (1.94595, 18)),
        (-0.4773, 0.0111, (1.84445, 24.1)),
        (1.458, d29, None),
        (0.7868, 0.0555, (1.66949, 51.3)),  # 30
        (16.6066, d31, None),
        (2.0709, 0.0111, (1.90193, 24.6)),
        (0.6912, 0.0895, None),
        (-24.3381, 0.0694, (1.6252, 32.7)),
        (-0.6477, 0.0001, (1.56732, 42.8)),  # 35
        (-0.6477, 0.0139, (1.61072, 50.1)),
        (1.0227, d37, None),
        (1.1117, 0.0567, (1.95375, 32.3)),
        (-18.7882, d39, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
