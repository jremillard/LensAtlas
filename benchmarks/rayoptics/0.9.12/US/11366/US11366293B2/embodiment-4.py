"""Wide-angle lens, 4 elements, 1.213 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.551364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-99.0, 1.5206, -5.8205, 37.849, -187.08, 589.82, -993.61, 647.97),
    3: (6.8804, 1.7396, -30.387, 1050.5, -24167.0, 313840.0, -2128800.0, 5685000.0),
    5: (-5.0214, 0.27039, 4.7739, -104.47, 1320.0, -8593.4, 26701.0, -31125.0),
    6: (-50.552, -3.1638, 11.461, -41.827, 99.336, -131.83, 70.136, 4.8319),
    7: (-5.0783, 0.14547, -0.90154, 3.1679, -10.983, 20.843, -19.362, 6.5493),
    8: (-1.1647, 1.4656, -4.2493, 10.986, -28.006, 46.586, -40.902, 14.441),
    9: (-1.9989, -1.144, 10.354, -34.991, 65.362, -72.206, 43.969, -11.201),
    10: (-3.7566, -1.3033, 6.897, -12.87, 12.6, -6.8766, 1.9494, -0.21767),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.37, None),  # 1
    (2.961, 0.268, 1.6153),
    (0.991, 0.102, None),
    (0.0, 0.038, None),  # 4: stop
    (6.861, 0.956, 1.5444),  # 5
    (1.114, 0.068, None),
    (0.443, 0.82, 1.5444),
    (-0.737, 0.237, None),
    (-0.338, 0.337, 1.67),
    (-0.571, 0.381, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.177, None),  # 12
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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
lens = build(ROWS, angle=51.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
