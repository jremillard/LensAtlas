# Miniature camera lens, 6 elements, 2.825 mm

- lens: US9279958B2/example-2
- source: US9279958B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.825
- f_number: 2.5
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.825 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.25406 | 1.03848 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 5.48929 | 1.03794 | air | asphere |
| 3 | 5.13311 | 0.45893 | 1.63361 / 23.62 | element 2, asphere |
| 4 | 11.33605 | 1.19535 | air | asphere |
| 5 | infinity | 0.09177 | air | stop |
| 6 | 2.43283 | 0.7631 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -2.80994 | 0.27592 | air | asphere |
| 8 | -3.40196 | 0.48328 | 1.63361 / 23.62 | element 4, asphere |
| 9 | 4.59398 | 0.52373 | air | asphere |
| 10 | -13.68936 | 1.397 | 1.54488 / 54.87 | element 5, asphere |
| 11 | -0.86292 | 0.08152 | air | asphere |
| 12 | 200 | 0.60132 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.18062 | 0.63328 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.54962 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.942426452 | 8.1890968E-02 | -1.4195925E-01 | 2.2795032E-01 | -2.4608825E-01 | 1.6374093E-01 | -6.7292909E-02 | 1.6732229E-02 |
| 2 | -0.29700287 | 4.2277983E-01 | -1.8637528E+00 | 4.7267616E+00 | -7.0054456E+00 | 6.4074773E+00 | -3.6754846E+00 | 1.2842471E+00 |
| 3 | -1.97581428 | 9.2319513E-02 | -1.3299679E-02 | 1.819799E-01 | -8.8337398E-01 | 1.6050015E+00 | -1.5212513E+00 | 7.7890197E-01 |
| 4 | -1.3288682 | 5.913263E-03 | 6.8180854E-01 | -2.3439766E+00 | 4.1757189E+00 | -4.3141708E+00 | 2.5086141E+00 | -7.2549549E-01 |
| 6 | 1.813946 | 5.4270985E-02 | -5.4770952E-01 | 4.0159752E+00 | -1.6322995E+01 | 3.9377569E+01 | -5.8762645E+01 | 5.3273144E+01 |
| 7 | -6.9875789 | 2.9466781E-01 | -4.4618408E+00 | 2.6538542E+01 | -9.0325018E+01 | 1.8887761E+02 | -2.4776805E+02 | 1.9881915E+02 |
| 8 | 4.8435369 | 1.8940624E-01 | -3.5691174E+00 | 1.7736169E+01 | -5.1746661E+01 | 9.4080079E+01 | -1.0797754E+02 | 7.5799118E+01 |
| 9 | -2.0955538 | -1.9126058E-01 | 7.4741895E-01 | -2.5525406E+00 | 5.0193433E+00 | -5.8967899E+00 | 4.011234E+00 | -1.2490591E+00 |
| 10 | -2.4470297 | 1.4685638E-01 | -1.0691672E+00 | 3.5654333E+00 | -7.0944876E+00 | 9.0449528E+00 | -7.6607888E+00 | 4.2107467E+00 |
| 11 | -3.4304474 | 8.7752849E-01 | -5.5571326E+00 | 1.6263129E+01 | -2.9258886E+01 | 3.4166091E+01 | -2.594839E+01 | 1.2375768E+01 |
| 12 | -7.9979736 | 1.0506603E+00 | -3.8021E+00 | 6.9037127E+00 | -7.9701957E+00 | 6.0090848E+00 | -2.9278488E+00 | 8.9104892E-01 |
| 13 | -6.5805058 | 5.5671621E-01 | -2.1385359E+00 | 3.6908467E+00 | -3.8765813E+00 | 2.6172124E+00 | -1.1374236E+00 | 3.0774037E-01 |

| surface | A11 | A12 |
|---|---|---|
| 1 | -2.3093749E-03 | 1.3569096E-04 |
| 2 | -2.4861237E-01 | 2.0337037E-02 |
| 3 | -2.0596278E-01 | 2.2937483E-02 |
| 4 | 4.9825167E-02 | 1.4692655E-02 |
| 6 | -2.6865011E+01 | 5.7085864E+00 |
| 7 | -8.9264849E+01 | 1.7167279E+01 |
| 8 | -2.9568327E+01 | 4.9295607E+00 |
| 9 | -6.7099609E-02 | 1.1065354E-01 |
| 10 | -1.3702376E+00 | 1.9890314E-01 |
| 11 | -3.3703335E+00 | 3.999746E-01 |
| 12 | -1.5473804E-01 | 1.1748982E-02 |
| 13 | -4.7182205E-02 | 3.1270684E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.825 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.513 | mm | 0.00605 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
