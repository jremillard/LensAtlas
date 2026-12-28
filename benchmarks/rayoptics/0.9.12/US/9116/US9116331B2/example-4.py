"""US9116331B2/example-4: zoom lens, 18 elements, 47.514 to 59.393 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d12, d18, d20, d22, d24
    1: (47.514, 3.401, 21.459, 97.952, 4.376, 3.04, 22.573, 3.837),
    2: (52.793, 3.401, 19.446, 84.823, 25.939, 3.089, 13.773, 4.155),
    3: (59.393, 3.4, 17.401, 72.952, 47.811, 3.0, 3.0, 5.016),
}


def rows(d12, d18, d20, d22, d24):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (253.74, 13.058, (1.5168, 64.2)),  # 1
        (-909.688, 0.3, None),
        (782.738, 7.0, (1.497, 81.61)),
        (92.067, 15.706, None),
        (834.102, 4.0, (1.497, 81.61)),  # 5
        (125.184, 29.774, None),
        (-69.594, 5.0, (1.60342, 38)),
        (1088.314, 4.617, None),
        (-1133.268, 23.718, (1.7725, 49.65)),
        (-87.531, 60.198, None),  # 10
        (68.027, 6.422, (1.6727, 32.17)),
        (79.601, d12, None),
        (-105.942, 3.0, (1.56883, 56.04)),
        (63.75, 2.131, None),
        (67.186, 15.612, (1.497, 81.61)),  # 15
        (-109.671, 0.3, None),
        (173.604, 7.318, (1.497, 81.61)),
        (-298.846, d18, None),
        (-82.905, 2.0, (1.497, 81.61)),
        (155.543, d20, None),  # 20
        (107.858, 3.47, (1.6727, 32.17)),
        (155.7, d22, None),
        (71.507, 4.013, (1.6727, 32.17)),
        (141.972, d24, None),
        (0.0, 60.617, None),  # 25: stop
        (-48.837, 2.193, (1.8061, 40.73)),
        (411.927, 2.614, None),
        (2356.531, 10.595, (1.497, 81.61)),
        (-55.499, 0.3, None),
        (185.845, 11.34, (1.497, 81.61)),  # 30
        (-92.2, 0.3, None),
        (132.984, 3.0, (1.7433, 49.23)),
        (88.416, 4.124, None),
        (136.765, 8.615, (1.497, 81.61)),
        (-306.015, 0.3, None),  # 35
        (109.334, 7.049, (1.497, 81.61)),
        (600.954, 24.536, None),
        (0.0, 116.5, (1.5168, 64.2)),
        (0.0, 5.0, None),
        (0.0, 3.0, (1.48749, 70.45)),  # 40
        (0.0, 0.5, None),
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
