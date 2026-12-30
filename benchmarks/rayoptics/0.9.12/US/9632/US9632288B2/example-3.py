"""Camera lens, 6 elements, 4.64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6
    8: (0.0, -0.00012696502, 0.00057692717, 8.5967711e-07, -0.0002963118),
    9: (0.0, 0.00075253811, -0.0015523057, 0.00045510611, -0.00023896013),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.6714, 1.60001, 1.9037),  # 1
    (2.9037, 1.49997, None),
    (22.7597, 2.39996, 1.9037),
    (-8.4694, 0.5, None),
    (0.0, 1.25, None),  # 5
    (22.152, 0.98387, 1.9229),
    (6.2, 0.51, None),
    (0.0, 2.39997, 1.8061),
    (-5.1371, 0.10724, None),
    (6.6027, 3.1, 1.618),  # 10
    (-6.6027, 0.8, None),
    (-5.2467, 0.7, 1.9229),
    (0.0, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 1.97002, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
print(json.dumps(out))
