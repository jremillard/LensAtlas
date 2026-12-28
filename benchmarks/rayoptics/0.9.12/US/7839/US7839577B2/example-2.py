"""US7839577B2/example-2: zoom lens, 16 elements, 18.4 to 102 mm, f/3.6 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (18.4, 3.6, 38.8, 2.311, 26.102, 2.229, 14.821, 38.501231),
    2: (57.9, 4.9, 13.2, 28.682, 7.93, 7.652, 9.399, 57.178532),
    3: (102.0, 5.5, 7.6, 42.454, 3.009, 9.49, 7.56, 64.6399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.8664, 9.451e-06, -2.9267e-08, 6.5596e-11, -7.6576e-14),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.6802, 1.8, (1.84666, 23.78)),  # 1
        (68.1439, 6.4, (1.603112, 60.67)),
        (-10706.077, 0.1, None),
        (59.5915, 4.4, (1.696797, 55.52)),
        (197.1533, d5, None),  # 5
        (208.8051, 0.2, (1.55389, 38.09)),
        (138.7145, 1.2, (1.834807, 42.72)),
        (14.0334, 5.968, None),
        (-103.8829, 1.0, (1.834807, 42.72)),
        (30.7134, 0.3, None),  # 10
        (23.1806, 5.4, (1.84666, 23.78)),
        (-52.0011, 0.402, None),
        (-37.9623, 1.0, (1.834807, 42.72)),
        (234.4892, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (27.4176, 0.8, (1.84666, 23.78)),
        (16.5023, 3.6, (1.49782, 82.52)),
        (-35.1294, 0.2, None),
        (29.3619, 2.0, (1.670029, 47.24)),
        (146.7659, d20, None),  # 20
        (-47.7153, 0.8, (1.696797, 55.52)),
        (13.761, 2.2, (1.85026, 32.35)),
        (34.5975, d23, None),
        (-185.952, 3.6, (1.5168, 64.1)),
        (-22.8194, 0.2, None),  # 25
        (51.1331, 6.5, (1.48749, 70.41)),
        (-17.762, 1.2, (1.85026, 32.35)),
        (-61.6347, d28, None),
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
