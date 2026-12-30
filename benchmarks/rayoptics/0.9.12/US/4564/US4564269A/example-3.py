"""Wide projection television lens with a cooled tube, 103.5 mm F/1.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 933.332  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.5691e-07, -4.0068e-11, 2.1016e-14, -3.7685e-18),
    6: (0.0, 9.5381e-08, -7.3871e-11, 1.228e-14, -3.3177e-18),
    7: (-1.0, -2.2891e-06, 1.2283e-10, 8.423e-14, -2.0592e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (258.591, 11.0, 1.4938),  # 1
    (-383.684, 90.0, None),
    (97.238, 22.0, 1.62286),
    (-114.795, 3.0, None),
    (-88.542, 5.0, 1.59048),  # 5
    (-130.879, 57.5, None),
    (-49.159, 5.0, 1.4938),
    (0.0, 5.0, 1.45),
    (0.0, 8.0, 1.51872),  # 9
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
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
