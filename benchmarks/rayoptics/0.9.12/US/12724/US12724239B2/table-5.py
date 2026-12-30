"""Camera lens, 6 elements, 35.218 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 26.6028

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (26.869, -7.8085e-05, 8.4246e-09, -4.6595e-09, 1.269e-10, -1.9703e-12, 1.9242e-14, -1.1519e-16, 3.8631e-19, -5.5718e-22),
    5: (-172.849, -0.00010148, 1.1103e-07, 2.2981e-09, -4.833e-11, 6.8518e-13, -6.5998e-15, 3.9143e-17, -1.2737e-19, 1.7238e-22),
    8: (0.568364, 2.0407e-05, 9.987e-07, -4.3079e-08, 1.4568e-09, -3.156e-11, 4.4372e-13, -3.9258e-15, 1.9787e-17, -4.3356e-20),
    9: (0.391365, 1.9163e-05, 2.0382e-07, -4.3174e-09, 9.5681e-11, -1.275e-12, 1.0361e-14, -4.9958e-17, 1.3229e-19, -1.5069e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.327, 2.6, 1.9108),  # 1
    (0.0, 6.033, 1.9108),  # 2: stop
    (-116.006, 1.623, None),
    (134.942, 5.22, 1.8061),
    (-131.487, 0.19, None),  # 5
    (49.499, 1.5, 1.8467),
    (15.498, 11.925, None),
    (-15.629, 5.578, 1.8061),
    (-16.29, 4.411, None),
    (23.548, 10.009, 1.9108),  # 10
    (234.301, 3.022, None),
    (-37.855, 1.5, 1.62),
    (51.66, 1.823, None),
    (0.0, 0.5, 1.4585),
    (0.0, 1.280461, None),  # 15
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
lens = build(ROWS, angle=15.12)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
