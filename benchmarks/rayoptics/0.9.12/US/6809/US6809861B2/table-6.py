"""End lens with cylinders for the illumination of a stereo microscope, 68.9 and 90 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 480.0  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, -0.00052471, 4.199e-07, -5.7787e-09, 3.6132e-11, -7.439e-14),
    14: (0.0, -0.0061257, 1.349e-06, -6.6113e-09, 3.5463e-11, -5.8248e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (0.0, -10.0, None),
    (55.175, 2.5, 1.60711),
    (27.629, 11.0, None),
    (0.0, 15.0, 1.52236),  # 5
    (0.0, 15.0, 1.52236),
    (0.0, 5.0, None),
    (71.316, 8.5, 1.41623),
    (0.0, 8.0, None),
    (0.0, 16.0, 1.52236),  # 10
    (0.0, 16.0, 1.52236),
    (0.0, 6.5, None),
    (0.0, 8.5, 1.41623),
    (-64.667, 3.5, None),
    (0.0, 16.0, 1.52236),  # 15
    (0.0, 16.0, 1.52236),
    (0.0, 78.0, None),  # 17
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf_y"] = focus(lens)
out["bf_x"] = focus(lens)
out["f_y"] = None  # this program cannot calculate it
out["f_x"] = None  # this program cannot calculate it
print(json.dumps(out))
