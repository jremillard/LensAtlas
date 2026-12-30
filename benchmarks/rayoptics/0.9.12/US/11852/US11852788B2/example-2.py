"""Wide-angle lens, 5 elements, 3.12 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.41929

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2109559, -0.09996069, 0.03197735, 0.04880749, -0.06589971, 0.01306139, 0.0, 0.0, 0.0),
    2: (0.0, 0.4153751, -0.5307388, 3.999971, -20.51096, 69.66191, -149.642, 199.7098, -152.2685, 50.11105),
    4: (0.0, 0.03074407, 0.1738292, -2.426969, 15.13127, -59.38473, 145.9166, -220.8024, 186.4242, -67.00158),
    5: (2.473573, 0.04041213, -0.09343469, -0.226011, 3.595489, -14.11085, 27.1445, -28.25823, 14.92937, -2.982966),
    6: (0.0, -0.03722932, -0.1692019, 0.7633633, -1.476089, 0.8047677, 2.03501, -4.591255, 3.715795, -1.088551),
    7: (0.0, -0.005008506, -0.2926844, 1.536549, -4.611298, 8.98368, -11.17778, 8.541977, -3.669728, 0.684489),
    8: (4.527758, 0.09668611, -0.463308, 2.027464, -5.376142, 8.577275, -8.323212, 4.788903, -1.476156, 0.1799973),
    9: (-2.205091, 0.008548945, -0.134591, 0.2698446, -0.3552437, 0.2741682, -0.1204685, 0.02668885, -0.001652235, -0.0001985994),
    10: (-1.0, 0.03217041, -0.1091984, 0.262285, -0.413945, 0.3616446, -0.1888377, 0.05764007, -0.009350407, 0.0006181038),
    11: (-1.0, 0.03737819, -0.01435689, -0.00534693, -0.000809079, 0.002743274, -0.001111915, 0.0002067049, -1.904782e-05, 7.043271e-07),
    12: (-1.0, -0.03325624, -0.09159388, 0.09535486, -0.04229972, 0.0107647, -0.001686329, 0.0001615808, -8.726946e-06, 2.041658e-07),
    13: (-2.02388, -0.1944026, 0.1086581, -0.04571624, 0.01380227, -0.002829624, 0.0003798677, -3.192022e-05, 1.523866e-06, -3.153581e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.851, 0.3275, 1.535),  # 1
    (3.2018, 0.4457, None),
    (0.0, -0.0087, None),
    (6.3718, 0.625, 1.544),
    (-1.8016, 0.025, None),  # 5
    (7.198, 0.3, 1.671),
    (3.6626, 0.3576, None),
    (-3.8709, 1.54, 1.535),
    (-1.116, 0.02, None),
    (0.0, 0.485, 1.671),  # 10
    (0.0, 0.2227, None),
    (0.0, 0.595, 1.639),
    (1.4622, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.3549, None),  # 15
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
lens = build(ROWS, angle=53.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
