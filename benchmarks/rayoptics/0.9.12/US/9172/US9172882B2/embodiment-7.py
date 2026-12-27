"""US9172882B2/embodiment-7: zoom lens, 26 elements, 1 to 3.198 mm, f/4.16 to 4.15. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d8, d14, d23, d33, d35, d41, d43
    1: (0.9999, 4.16082, 17.0443, 0.0161, 0.6502, 0.23, 0.0934, 0.1612, 0.0376, 0.603694),
    2: (1.7886, 4.18075, None, 0.3591, 0.3073, 0.1325, 0.0858, 0.1688, 0.1344, 0.603749),
    3: (3.1977, 4.15496, None, 0.6595, 0.0069, 0.0155, 0.2437, 0.0108, 0.2515, 0.604094),
}


def rows(d8, d14, d23, d33, d35, d41, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (3.8716, 0.0277, (1.95375, 32.3)),  # 1
        (3.285, 0.0001, (1.56732, 42.8)),
        (3.285, 0.1109, (1.497, 81.6)),
        (-4.7217, 0.0069, None),
        (0.9917, 0.0277, (1.90366, 31.3)),  # 5
        (0.7669, 0.0001, (1.56732, 42.8)),
        (0.7669, 0.159, (1.497, 81.6)),
        (11.0144, d8, None),
        (8.7334, 0.0179, (1.90366, 31.3)),
        (0.3955, 0.0001, (1.56732, 42.8)),  # 10
        (0.3955, 0.0831, (1.94595, 18)),
        (0.8553, 0.0736, None),
        (-0.9939, 0.0166, (1.62041, 60.3)),
        (19.5253, d14, None),
        (1.4386, 0.0386, (2.001, 29.1)),  # 15
        (-2.6612, 0.0042, None),
        (0.5602, 0.0338, (1.90366, 31.3)),
        (0.9193, 0.0488, None),
        (6.7445, 0.0111, (1.94595, 18)),
        (0.7196, 0.1757, None),  # 20
        (0.0, 0.0648, None),  # 21: stop
        (-0.7695, 0.0394, (1.80518, 25.5)),
        (-1.0305, d23, None),
        (2.7894, 0.0139, (2.00069, 25.5)),
        (0.5952, 0.0001, (1.56732, 42.8)),  # 25
        (0.5952, 0.0537, (1.59349, 67)),
        (-1.0614, 0.0028, None),
        (1.1643, 0.034, (2.001, 29.1)),
        (-2.7746, 0.0265, None),
        (-1.6635, 0.0431, (1.94595, 18)),  # 30
        (-0.4564, 0.0001, (1.56732, 42.8)),
        (-0.4564, 0.0111, (1.844, 24.8)),
        (1.3513, d33, None),
        (0.6897, 0.0555, (1.6502, 55.7)),
        (15.3591, d35, None),  # 35
        (1.5828, 0.0111, (1.95375, 32.3)),
        (0.5868, 0.0429, None),
        (17.8797, 0.0365, (1.64, 60.2)),
        (-1.0112, 0.0714, None),
        (-1.3976, 0.0112, (1.6, 42.5)),  # 40
        (0.8493, d41, None),
        (0.9129, 0.0435, (1.94595, 18)),
        (3.1679, d43, None),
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
