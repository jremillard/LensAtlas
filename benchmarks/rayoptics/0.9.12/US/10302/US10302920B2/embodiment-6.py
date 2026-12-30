"""Camera lens for visible and infrared light, 6 elements, 4.633 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.93042

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001981357, -1.340481e-06, 2.87798e-09, 0.0),
    2: (0.0, 0.0002761147, -6.527141e-06, 6.215075e-07, 0.0),
    4: (0.0, -0.002060557, -5.808618e-05, -1.898289e-05, 0.0),
    5: (0.0, -0.002885247, 0.0001238428, -7.844835e-06, 0.0),
    6: (0.0, -0.003808936, 0.0001507847, -1.544533e-06, 0.0),
    7: (0.0, -0.001473213, 3.64265e-05, -1.156921e-06, 0.0),
    8: (0.0, -0.0007430699, 3.759547e-05, -1.738054e-06, 0.0),
    9: (0.0, 0.0001146367, 3.20673e-05, 3.291454e-07, 0.0),
    10: (0.0, 0.0001844509, 1.923476e-05, -7.007774e-07, 0.0),
    11: (0.0, -0.001371738, 3.985607e-05, -1.359166e-07, 0.0),
    12: (0.0, -0.0008251547, 5.645082e-05, -1.685789e-07, 0.0),
    13: (0.0, -0.0004585916, -2.543423e-05, 9.692976e-07, -9.32047e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (76.22024782, 2.094, 1.569),  # 1
    (5.493555726, 11.498, None),
    (0.0, 0.2, None),
    (233.7424655, 3.249, 1.904),
    (-6.930187522, 0.819, None),  # 5
    (-25.60651117, 2.0, 2.002),
    (11.67403806, 0.019, None),
    (13.10878197, 4.442, 1.517),
    (-6.045001257, 0.208, None),
    (11.107377, 5.728, 1.517),  # 10
    (-10.53708859, 0.407, None),
    (-7.187644648, 2.006, 2.002),
    (39.985766, 0.331, None),
    (0.0, 1.192, 1.517),
    (0.0, 0.808, None),  # 15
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
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
