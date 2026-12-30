"""Telephoto lens, 21 elements, 780 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 134.483

ROWS = [  # radius (0 is flat), thickness, index
    (278.114, 11.437, 1.433837),  # 1
    (-9931.397, 0.536, None),
    (118.79, 17.646, 1.433837),
    (411.233, 88.454, None),
    (80.169, 11.75, 1.437001),  # 5
    (-7177.582, 2.8, 1.90265),
    (70.344, 1.582, None),
    (75.393, 9.074, 1.437001),
    (609.803, 23.491, None),
    (149.143, 7.987, 1.66382),  # 10
    (-111.061, 1.8, 1.83481),
    (276.625, 15.689, None),
    (0.0, 16.594, None),
    (-2132.794, 1.4, 1.48749),
    (59.025, 34.974, None),  # 15
    (-100.905, 3.0, 1.552981),
    (-67.183, 1.5, None),
    (913.713, 3.8, 1.58144),
    (-64.402, 1.2, 1.59319),
    (77.939, 2.7, None),  # 20
    (-251.245, 1.2, 1.59349),
    (144.773, 2.0, None),
    (48.967, 7.712, 1.58144),
    (-36.112, 1.6, 1.59319),
    (2585.012, 8.971, None),  # 25
    (-64.468, 1.6, 1.92286),
    (41.597, 7.601, 1.62004),
    (-60.377, 5.315, None),
    (118.399, 9.843, 1.737999),
    (-31.787, 1.6, 1.59349),  # 30
    (-65.797, 5.539, None),
    (-61.04, 1.6, 1.883),
    (62.377, 9.44, 1.737999),
    (-36.957, 1.6, 1.883),
    (-146.016, 72.384536, None),  # 35
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=1.57)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
